#!/usr/bin/env python3
"""Re-read overruled IBA rows against the PANTHER tree: plan, dossiers, apply.

The reading itself is done by agents, one batch each, from a dossier this script writes:
for every row, the review's verdict and reasons next to what the gene's tree extract
(`GENE-phylo.yaml`) says about the same row. An agent returns, per row, how the tree
bears on the verdict, which sentences of the extract's summary to quote, and one or two
sentences for the reason. This script then makes those edits, and only those:

- quotes are assembled here from the extract's own sentences, never typed by an agent,
  and each is checked to be a verbatim part of the extract;
- edits go through `ai_gene_review.tools.review_row_edit`, which changes the text of one
  row and refuses a result that differs from the original by anything else;
- every edited review is validated, and put back as it was if it no longer validates;
- a history record is scaffolded for every review that changed.

Rows whose reading calls for a judgement the script cannot apply mechanically (a verdict
that the tree does not support, a reading the verifier rejects) are left untouched and
listed for adjudication.

Batches named ``g...`` are gene-review rows. Batches named ``f...`` are family-review
node assessments that dispute a PAINT placement, read against the family's node listing
(`<PTHR>-tree-nodes.yaml`) in the same way.

Usage (from the repository root):
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py plan [--families]
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py dossier g001 --out DIR
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py inputs g001 g002 --out DIR   # dossiers + workflow args
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py record g001 --analysis A.json [--verification V.json] --date YYYY-MM-DD
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py apply g001
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py finish --journal JOURNAL --date YYYY-MM-DD   # record + apply a workflow run
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py status
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py worklist        # needs-curator.yaml
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py requote         # complete the quotes of applied rows
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py references      # list quoted tree files under references
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py check           # is every applied row still the row its record vouches for?
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py changed-on-main BASE MAIN   # rows whose review row differs between two revisions
    uv run python projects/IBA_REVIEW/tree-rereview/tree_rereview.py vouch f014 PTHR43206 GO:0005739 --node PANTHER:PTN000241230 \\
        --date YYYY-MM-DD --changed "what main changed" --read "agrees: what was read"       # record a reading of a kept row
"""

from __future__ import annotations

import argparse
import contextlib
import csv
import hashlib
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import textwrap
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterable, Iterator, Mapping

import yaml

from ai_gene_review.etl.gene_phylo import read_iba_rows, read_paint_slice, resolve_seed
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease
from ai_gene_review.tools.review_row_edit import (
    RowEdit,
    RowEditError,
    add_reference,
    alias_count,
    apply_row_edits,
    one_paragraph,
)
from ai_gene_review.validation.family_residue_validator import PLACEMENT_DISPUTES, TREE_LISTING_SUFFIXES
from ai_gene_review.validation.tree_evidence import (
    OVERRULING_ACTIONS,
    adverse_sentences,
    phylo_reference_ids,
    quotes_from,
    sentences,
)

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
PLAN = HERE / "plan.yaml"
FAMILY_PLAN = HERE / "plan-families.yaml"
RUNS = HERE / "runs"
CANDIDATES = HERE.parent / "tree-evidence-candidates.yaml"
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

#: A batch is what one agent reads in one go: its dossier has to fit in a single file read.
ROWS_PER_BATCH = 24
DOSSIER_WIDTH = 220
SEEDS_SHOWN = 8
#: Seeds of a family assertion listed one by one in a dossier; all of them are counted.
SEEDS_LISTED = 20
#: Readings whose edit is a quote plus a sentence: nothing in the review is contradicted.
ADDITIVE = {"SUPPORTS", "NOT_A_TREE_ARGUMENT", "PAINT_ALREADY_REMOVED"}
READINGS = [*sorted(ADDITIVE), "REASON_CONTRADICTED", "VERDICT_UNSUPPORTED", "LOSS_TOO_BROAD", "LOSS_APPLIES", "CANNOT_TELL"]
CANDIDATE_GROUPS = {
    "paralog_claim_without_duplication": "overruled as a paralog, but the tree shows only ortholog seeds and no duplication on the path",
    "paint_loss_on_path": "PAINT has removed this term on the path to the gene and not asserted it again below",
    "overruled_though_gene_is_a_seed": "the gene's own experimental annotation is among the seeds of this row",
}


def load(path: Path) -> Any:
    """A YAML file's content."""
    return yaml.load(path.read_text(encoding="utf-8"), Loader=Loader)


def mapping(value: Any) -> dict[str, Any]:
    """``value`` when it is a mapping, otherwise an empty one."""
    return value if isinstance(value, dict) else {}


def gene_paths(gene: str) -> tuple[Path, Path, Path]:
    """Review, extract and GOA file of ``org/GENE``."""
    organism, name = gene.split("/")
    folder = ROOT / "genes" / organism / name
    return folder / f"{name}-ai-review.yaml", folder / f"{name}-phylo.yaml", folder / f"{name}-goa.tsv"


def candidate_flags() -> dict[tuple[str, str], list[str]]:
    """``(gene, term)`` of every row on the candidate list, with the groups it is in."""
    flags: dict[tuple[str, str], list[str]] = {}
    doc = load(CANDIDATES)
    for group in CANDIDATE_GROUPS:
        for row in doc[group]["rows"]:
            flags.setdefault((row["gene"], row["term"]), []).append(group)
    return flags


def cites_extract(review: dict[str, Any], own: set[str], term: str) -> bool:
    """True when the row already quotes its own extract, with a quote that names the term."""
    for item in review.get("supported_by") or []:
        if isinstance(item, dict) and str(item.get("reference_id", "")) in own:
            if term in str(item.get("supporting_text", "")):
                return True
    return False


def extract_rows(extract: dict[str, Any]) -> dict[tuple[str, bool], tuple[dict[str, Any], dict[str, Any]]]:
    """``(term, negated)`` of every row of an extract, with its tree section and the row."""
    found: dict[tuple[str, bool], tuple[dict[str, Any], dict[str, Any]]] = {}
    for tree in extract.get("trees") or []:
        for row in tree["rows"]:
            found.setdefault((row["term"]["id"], bool(row["negated"])), (tree, row))
    return found


def target_rows(gene: str, flags: dict[tuple[str, str], list[str]]) -> list[dict[str, Any]]:
    """The rows of one gene still to be read: ``term``, ``negated``, ``kind``, ``action``.

    ``overruled`` rows are IBA rows with an overruling action that are still in the gene's
    GOA file and do not yet quote the extract. ``kept_under_loss`` rows are on the
    candidate list because PAINT has removed the term on the path while the review keeps it.
    """
    review_path, extract_path, goa_path = gene_paths(gene)
    if not (review_path.exists() and extract_path.exists() and goa_path.exists()):
        return []
    review = load(review_path) or {}
    current = {(row.term_id, row.negated) for row in read_iba_rows(goa_path)}
    in_extract = extract_rows(load(extract_path) or {})
    own = phylo_reference_ids(review_path)
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, bool]] = set()
    for annotation in review.get("existing_annotations") or []:
        if not isinstance(annotation, dict) or annotation.get("evidence_type") != "IBA":
            continue
        body = mapping(annotation.get("review"))
        term = mapping(annotation.get("term")).get("id", "")
        key = (term, bool(annotation.get("negated")))
        if key in seen or key not in current or key not in in_extract:
            continue
        action = body.get("action", "")
        loss = "paint_loss_on_path" in flags.get((gene, term), [])
        if action in OVERRULING_ACTIONS and not cites_extract(body, own, term):
            kind = "overruled"
        elif loss and action not in OVERRULING_ACTIONS and not key[1]:
            kind = "kept_under_loss"
        else:
            continue
        seen.add(key)
        rows.append({"term": term, "negated": key[1], "kind": kind, "action": action})
    return rows


def build_plan() -> dict[str, Any]:
    """Batches of genes: genes with a candidate row first, about ``ROWS_PER_BATCH`` rows each."""
    flags = candidate_flags()
    flagged = {gene for gene, _ in flags}
    genes = sorted(
        str(path.parent.relative_to(ROOT / "genes")) for path in (ROOT / "genes").glob("*/*/*-phylo.yaml")
    )
    work = [(gene, target_rows(gene, flags)) for gene in genes]
    work = [(gene, rows) for gene, rows in work if rows]
    work.sort(key=lambda item: (item[0] not in flagged, item[0]))
    batches: list[dict[str, Any]] = []
    for gene, rows in work:
        if not batches or batches[-1]["rows"] + len(rows) > ROWS_PER_BATCH:
            batches.append({"id": f"g{len(batches) + 1:03d}", "rows": 0, "genes": []})
        batches[-1]["rows"] += len(rows)
        batches[-1]["genes"].append(gene)
    return {
        "generated_by": "projects/IBA_REVIEW/tree-rereview/tree_rereview.py plan",
        "genes": len(work),
        "rows": sum(len(rows) for _, rows in work),
        "rows_overruled": sum(row["kind"] == "overruled" for _, rows in work for row in rows),
        "rows_kept_under_loss": sum(row["kind"] == "kept_under_loss" for _, rows in work for row in rows),
        "batches": batches,
    }


def is_family_batch(batch: str) -> bool:
    """True for a batch of family node assessments (``f...``)."""
    return batch.startswith("f")


def build_family_plan() -> dict[str, Any]:
    """Batches of family reviews whose node assessments dispute a placement without a tree listing."""
    families = sorted(path.parent.name for path in (ROOT / "interpro" / "panther").glob("*/*-review.yaml"))
    work = [(family, family_target_rows(family)) for family in families]
    work = [(family, rows) for family, rows in work if rows]
    batches: list[dict[str, Any]] = []
    for family, rows in work:
        if not batches or batches[-1]["rows"] + len(rows) > ROWS_PER_BATCH:
            batches.append({"id": f"f{len(batches) + 1:03d}", "rows": 0, "families": []})
        batches[-1]["rows"] += len(rows)
        batches[-1]["families"].append(family)
    return {
        "generated_by": "projects/IBA_REVIEW/tree-rereview/tree_rereview.py plan --families",
        "families": len(work),
        "rows": sum(len(rows) for _, rows in work),
        "batches": batches,
    }


def plan_batch(batch: str) -> dict[str, Any]:
    """One batch of the committed plans."""
    path = FAMILY_PLAN if is_family_batch(batch) else PLAN
    for entry in load(path)["batches"]:
        if entry["id"] == batch:
            return entry
    raise SystemExit(f"no batch {batch} in {path.relative_to(ROOT)}")


def batch_rows(batch: str) -> list[dict[str, Any]]:
    """Every row of a batch still to be read, with the gene or family it belongs to."""
    entry = plan_batch(batch)
    if is_family_batch(batch):
        return [{"family": family, **row} for family in entry["families"] for row in family_target_rows(family)]
    flags = candidate_flags()
    rows = []
    for gene in entry["genes"]:
        for row in target_rows(gene, flags):
            marked = flags.get((gene, row["term"]))
            rows.append({"gene": gene, **row, **({"flags": marked} if marked else {})})
    return rows


@lru_cache(maxsize=None)
def family_names(family: str) -> dict[str, str]:
    """Accession to ``GENE (protein name)`` from a family's member table, when there is one."""
    path = ROOT / "interpro" / "panther" / family / f"{family}-entries.csv"
    if not path.exists():
        return {}
    with path.open(encoding="utf-8", newline="") as handle:
        return {
            rec["id"]: " ".join(part for part in (rec.get("gene", ""), f"({rec['name']})" if rec.get("name") else "") if part)
            for rec in csv.DictReader(handle)
        }


def _clip(text: Any, limit: int) -> str:
    flat = one_paragraph(str(text or ""))
    return flat if len(flat) <= limit else flat[: limit - 1] + "…"


def _seed_line(seed: dict[str, Any], names: dict[str, str]) -> str:
    name = names.get(seed.get("accession", ""), "")
    parts = [seed["id"], seed.get("organism", ""), name, seed.get("subfamily", "")]
    relation = seed.get("relation", "not in this tree")
    if relation == "ORTHOLOG":
        if seed.get("transfers_between"):
            relation = "ORTHOLOG across horizontal-transfer nodes"
        elif seed.get("duplications_between"):
            relation = "ORTHOLOG across later duplications"
        else:
            relation = "ONE-TO-ONE ORTHOLOG"
    parts.append(relation)
    if "mrca" in seed:
        parts.append(f"joins the gene at {seed['mrca']} ({seed.get('mrca_event', '').lower()})")
    for key, noun in (("duplications_between", "duplication"), ("transfers_between", "horizontal-transfer node")):
        if seed.get(key):
            parts.append(f"{seed[key]} {noun}{'' if seed[key] == 1 else 's'} between")
    if "identity" in seed:
        text = f"identity {round(seed['identity'] * 100)}% over {seed.get('aligned', '?')} columns"
        if "covers_target" in seed and "covers_seed" in seed:
            text += f" (covers {round(seed['covers_target'] * 100)}% of the gene, {round(seed['covers_seed'] * 100)}% of the seed)"
        parts.append(text)
    return "  - " + "; ".join(part for part in parts if part)


def dossier_rows(gene: str, flags: dict[tuple[str, str], list[str]]) -> Iterator[str]:
    """The dossier text of one gene's rows."""
    review_path, extract_path, _ = gene_paths(gene)
    review = load(review_path) or {}
    in_extract = extract_rows(load(extract_path) or {})
    annotations = [a for a in review.get("existing_annotations") or [] if isinstance(a, dict)]
    yield f"## GENE {gene} ({review.get('id', '?')}, {review.get('gene_symbol', '?')})"
    yield f"description: {_clip(review.get('description'), 320)}"
    for target in target_rows(gene, flags):
        term, negated = target["term"], target["negated"]
        annotation = next(
            a for a in annotations
            if a.get("evidence_type") == "IBA" and (a.get("term") or {}).get("id") == term and bool(a.get("negated")) == negated
        )
        body = annotation["review"]
        tree, row = in_extract[(term, negated)]
        node = next(n for n in tree["nodes"] if n["node"] == row["ibd_node"])
        yield ""
        yield f"### ROW {gene} | {term} | {row['term']['label']} | aspect {row['aspect']} | negated: {str(negated).lower()}"
        yield f"kind: {target['kind']}    action: {target['action']}"
        for group in flags.get((gene, term), []):
            yield f"FLAG {group}: {CANDIDATE_GROUPS[group]}"
        yield f"review.summary: {_clip(body.get('summary'), 900)}"
        yield f"review.reason: {_clip(body.get('reason'), 2500) or '(none)'}"
        propagation = mapping(body.get("propagation_review"))
        if propagation:
            sources = "; ".join(
                f"{s.get('source_id')} [{s.get('source_status', '')}] {_clip(s.get('comment'), 200)}"
                for s in propagation.get("source_entities") or [] if isinstance(s, dict)
            )
            yield (
                f"propagation_review: root_cause={propagation.get('root_cause')}; "
                f"failure_modes={propagation.get('failure_modes') or []}; sources: {sources or '(none)'}"
            )
        support = "; ".join(
            f"{item.get('reference_id')} \"{_clip(item.get('supporting_text'), 220)}\""
            for item in body.get("supported_by") or [] if isinstance(item, dict)
        )
        yield f"existing supported_by: {support or '(none)'}"
        same_term = [
            f"{a.get('evidence_type')} {a.get('original_reference_id', '')} -> {(a.get('review') or {}).get('action')}"
            for a in annotations
            if a is not annotation and (a.get("term") or {}).get("id") == term and bool(a.get("negated")) == negated
        ]
        yield f"other rows of this review on the same term: {'; '.join(same_term) or '(none)'}"
        place = node.get("taxon") or " / ".join(
            part for part in (
                f"after {node['after']}" if node.get("after") else "",
                f"before {', '.join(node['before'])}" if node.get("before") else "",
            ) if part
        )
        target_leaf = tree["target"]
        facts = [
            f"family {tree['family']} ({tree.get('family_name', '')})",
            f"PAINT node {row['ibd_node']}: {node['event']} {place}; {'the family root; ' if node.get('is_root') else ''}"
            f"{node['leaves']} leaves, {node['species']} species, {node['subfamilies']} subfamilies",
            f"gene leaf {target_leaf['leaf']} in {target_leaf.get('subfamily', '?')} ({target_leaf.get('subfamily_name', '')})",
        ]
        for key in (
            "steps", "duplications_on_path", "transfers_on_path", "seeds_resolved", "seeds_unresolved", "seed_leaves",
            "seed_branches", "node_branches", "seed_mrca", "seed_mrca_steps_below_node", "target_in_seed_clade",
            "self_seed", "seeds_on_target_branch", "orthologs", "one_to_one_orthologs", "orthologs_across_transfers",
            "paralogs", "xenologs",
        ):
            if key in row:
                facts.append(f"{key}={row[key]}")
        losses = row.get("paint_losses_on_path") or []
        facts.append(
            "paint_losses_on_path=" + (
                "; ".join(
                    f"{loss['evidence']} at {loss['node']} ({loss['date']})"
                    + (f", re-asserted below at {loss['reasserted_below']}" if loss.get("reasserted_below") else ", NOT re-asserted below")
                    for loss in losses
                ) or "none"
            )
        )
        yield "tree facts: " + " | ".join(facts)
        names = family_names(tree["family"])
        seeds = {seed["id"]: seed for seed in tree["seeds"]}
        listed = sorted(
            (seeds[token] for token in row["seeds"] if token in seeds),
            key=lambda seed: (seed.get("relation") != "SELF", seed.get("tree_distance", 99.0)),
        )
        relations = Counter(seed.get("relation", "not in this tree") for seed in listed)
        counted = ", ".join(f"{count} {name.lower()}" for name, count in relations.most_common())
        shown = f"; the {SEEDS_SHOWN} nearest shown" if len(listed) > SEEDS_SHOWN else ""
        yield f"seeds of this row ({len(row['seeds'])}: {counted}{shown}):"
        for seed in listed[:SEEDS_SHOWN]:
            yield _seed_line(seed, names)
        yield "extract summary, by sentence (quote by number):"
        for number, sentence in enumerate(sentences(row["summary"]), 1):
            yield f"  [{number}] {sentence}"
        must = required_sentences({"kind": target["kind"], "action": target["action"]}, row["summary"], body)
        if must:
            yield "MUST QUOTE AND ADDRESS: " + "; ".join(f"[{number}] {what}" for number, what in must)


def write_dossier(batch: str, out: Path) -> Path:
    """Write the dossier of one batch and return its path."""
    entry = plan_batch(batch)
    if is_family_batch(batch):
        lines = [f"# Tree re-read dossier, batch {batch}: {len(entry['families'])} family reviews", ""]
        for family in entry["families"]:
            lines.extend(family_dossier_rows(family))
            lines.append("")
    else:
        flags = candidate_flags()
        lines = [f"# Tree re-read dossier, batch {batch}: {len(entry['genes'])} genes", ""]
        for gene in entry["genes"]:
            lines.extend(dossier_rows(gene, flags))
            lines.append("")
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{batch}.md"
    wrapped = [
        textwrap.fill(line, width=DOSSIER_WIDTH, subsequent_indent="      ", break_long_words=False, break_on_hyphens=False)
        if len(line) > DOSSIER_WIDTH else line
        for line in lines
    ]
    path.write_text("\n".join(wrapped), encoding="utf-8")
    return path


def workflow_inputs(batches: list[str], out: Path) -> list[dict[str, Any]]:
    """Write the dossiers of some batches and describe them for the reading workflow.

    ``flagged`` lists the rows a verifier must always check, as ``gene|term|negated``: rows
    on the candidate list, kept rows under a PAINT loss, and rows whose tree file has a
    sentence that stands against the verdict (:func:`required_sentences`).
    """
    inputs = []
    for batch in batches:
        entry = plan_batch(batch)
        rows = batch_rows(batch)
        inputs.append({
            "id": batch,
            "dossier": str(write_dossier(batch, out)),
            "units": len(entry["families" if is_family_batch(batch) else "genes"]),
            "rows": len(rows),
            "flagged": [
                "|".join(str(part).lower() if isinstance(part, bool) else str(part) for part in _key(row))
                for row in rows
                if row["kind"] != "overruled" or row.get("flags") or has_required_sentence(row)
            ],
        })
    return inputs


def has_required_sentence(row: dict[str, Any]) -> bool:
    """True when the tree file of a planned row has a sentence its reading must quote."""
    source = quote_source(row)
    if source is None:
        return False
    reached = matching_rows(load(review_path_of(unit_of(row))) or {}, row)
    return bool(required_sentences(row, source[0], reached[0] if reached else None))


def family_paths(family: str) -> tuple[Path, Path, Path]:
    """Review, node listing and PAINT slice of a family."""
    folder = ROOT / "interpro" / "panther" / family
    return folder / f"{family}-review.yaml", folder / f"{family}-tree-nodes.yaml", folder / f"{family}-paint.tsv"


def family_target_rows(family: str) -> list[dict[str, Any]]:
    """Node assessments of one family review that dispute a placement without citing a tree listing."""
    review_path, listing_path, _ = family_paths(family)
    if not (review_path.exists() and listing_path.exists()):
        return []
    rows: list[dict[str, Any]] = []
    seen: set[tuple[str, str, bool]] = set()
    for assessment in (load(review_path) or {}).get("node_assessments") or []:
        if not isinstance(assessment, dict) or assessment.get("assessment") not in PLACEMENT_DISPUTES:
            continue
        cited = any(
            isinstance(item, dict) and str(item.get("reference_id", "")).endswith(TREE_LISTING_SUFFIXES)
            for item in assessment.get("supported_by") or []
        )
        key = (
            str(assessment.get("node_id", "")),
            mapping(assessment.get("asserted_term")).get("id", ""),
            bool(assessment.get("negated")),
        )
        if cited or key in seen:
            continue
        seen.add(key)
        rows.append({"node": key[0], "term": key[1], "negated": key[2], "kind": "node", "action": assessment["assessment"]})
    return rows


def listing_assertion(listing: dict[str, Any], node: str, term: str, negated: bool) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """The listing's node entry and its assertion for a term; either may be missing."""
    entry = next((n for n in listing.get("nodes") or [] if n["node"] == node.removeprefix("PANTHER:")), None)
    if entry is None:
        return None, None
    found = next(
        (a for a in entry.get("assertions") or [] if a["term"] == term and bool(a.get("negated")) == negated),
        None,
    )
    return entry, found


@lru_cache(maxsize=1)
def release() -> PantherRelease | None:
    """The local PANTHER release database, when it has been fetched."""
    path = ROOT / DEFAULT_DB
    return PantherRelease(path) if path.exists() else None


def tree_context(family: str, node: str, term: str, negated: bool, affected: list[str]) -> list[str]:
    """Facts read off the release tree that the listing does not carry.

    For each seed of the assertion, its organism and subfamily; for each subfamily the
    review names as affected, how many of its leaves lie below the node and how many of
    the seeds are in it.
    """
    database = release()
    tree = database.tree(family) if database else None
    an = tree.an_of.get(node.removeprefix("PANTHER:")) if tree else None
    if database is None or tree is None or an is None:
        return []
    subfamily = tree.subfamily_of
    below = tree.leaves_below(an)
    slice_rows = read_paint_slice(family_paths(family)[2])
    tokens = [
        token
        for rec in slice_rows or []
        if rec["node"] == node.removeprefix("PANTHER:") and rec["go_id"] == term and (rec["negated"] == "true") == negated
        for token in rec["seeds"].split("|")
        if token and not token.startswith("PANTHER:")
    ]
    names = family_names(family)
    lines: list[str] = []
    if slice_rows is None:
        lines.append("  - the family has no PAINT slice here, so the seeds of this assertion are not known")
    seed_subfamilies: Counter[str] = Counter()
    for position, token in enumerate(tokens):
        leaf, _ = resolve_seed(token, tree, database)
        if leaf is not None:
            seed_subfamilies[subfamily.get(leaf, "?")] += 1
        if position >= SEEDS_LISTED:
            continue
        if leaf is None:
            lines.append(f"  - seed {token}: not a leaf of this tree")
            continue
        long_id = tree.nodes[leaf].long_id
        accession = long_id.rsplit("UniProtKB=", 1)[-1]
        lines.append(
            f"  - seed {token}: {long_id.split('|')[0]} {names.get(accession, '')} in {subfamily.get(leaf, '?')}; "
            f"{tree.depth(leaf) - tree.depth(an)} steps below the node" + ("" if tree.is_ancestor(an, leaf) else " (NOT below this node)")
        )
    if len(tokens) > SEEDS_LISTED:
        lines.append(f"  - the first {SEEDS_LISTED} of {len(tokens)} seeds are listed; the counts below are over all of them")
    for name in affected:
        short = name.removeprefix("PANTHER:")
        count = sum(subfamily.get(leaf) == short for leaf in below)
        seeds = "seeds not known" if slice_rows is None else f"{seed_subfamilies.get(short, 0)} of its seeds"
        lines.append(f"  - affected subfamily {short}: {count} of the node's {len(below)} leaves; {seeds}")
    return lines


def family_dossier_rows(family: str) -> Iterator[str]:
    """The dossier text of one family's disputed node assessments."""
    review_path, listing_path, _ = family_paths(family)
    review = load(review_path) or {}
    listing = load(listing_path) or {}
    yield f"## FAMILY {family} ({listing.get('family_name', '')}); tree of {listing.get('tree_leaves')} leaves in {listing.get('tree_species')} species"
    yield f"family summary: {_clip(review.get('summary'), 500)}"
    assessments = [a for a in review.get("node_assessments") or [] if isinstance(a, dict)]
    for target in family_target_rows(family):
        node, term, negated = target["node"], target["term"], target["negated"]
        assessment = next(
            a for a in assessments
            if a.get("node_id") == node and mapping(a.get("asserted_term")).get("id") == term and bool(a.get("negated")) == negated
        )
        entry, found = listing_assertion(listing, node, term, negated)
        yield ""
        yield f"### ROW {family} | {node} | {term} | {mapping(assessment.get('asserted_term')).get('label', '')} | negated: {str(negated).lower()}"
        yield f"kind: node    assessment: {target['action']}    PAINT evidence: {assessment.get('evidence', '?')}"
        yield f"assessment_reason: {_clip(assessment.get('assessment_reason'), 2500) or '(none)'}"
        affected = [str(s.get("id", "")) for s in assessment.get("affected_subfamilies") or [] if isinstance(s, dict)]
        if affected:
            yield "affected_subfamilies (review): " + "; ".join(
                f"{s.get('id', '').removeprefix('PANTHER:')} ({s.get('label', '')})" for s in assessment["affected_subfamilies"] if isinstance(s, dict)
            )
        yield "seeds (review): " + ("; ".join(str(s.get("id")) for s in assessment.get("seeds") or [] if isinstance(s, dict)) or "(none)")
        support = "; ".join(
            f"{item.get('reference_id')} \"{_clip(item.get('supporting_text'), 200)}\""
            for item in assessment.get("supported_by") or [] if isinstance(item, dict)
        )
        yield f"existing supported_by: {support or '(none)'}"
        other = [
            f"{mapping(a.get('asserted_term')).get('id')}{' NOT' if a.get('negated') else ''} -> {a.get('assessment')}"
            for a in assessments if a is not assessment and a.get("node_id") == node
        ]
        yield f"other assessments of this node in the review: {'; '.join(other) or '(none)'}"
        if entry is None:
            yield "LISTING: the tree listing has no entry for this node (it is not a node of this family's PANTHER 19.0 tree, or not in the family's PAINT slice)"
            continue
        place = entry.get("taxon") or " / ".join(
            part for part in (
                f"after {entry['after']}" if entry.get("after") else "",
                f"before {', '.join(entry['before'])}" if entry.get("before") else "",
            ) if part
        )
        yield (
            f"node (listing): {entry['event']} {place}; {'the family root; ' if entry.get('is_root') else ''}depth {entry.get('depth')}; "
            f"{entry['leaves']} leaves, {entry['species']} species, {entry['subfamilies']} subfamilies; largest subfamilies: "
            + ", ".join(f"{s['id'].split(':')[-1]} {s.get('name', '')} ({s['leaves']})" for s in entry.get("top_subfamilies") or [])
        )
        yield "branches below the node (listing): " + "; ".join(
            f"{b['node']} {b.get('event', '').lower()} {b.get('taxon') or ''} ({b['leaves']} leaves, {b.get('species', '?')} species)"
            for b in entry.get("branches") or []
        )
        yield "other terms PAINT places on this node (listing): " + (
            "; ".join(
                f"{a['term']}{' NOT' if a.get('negated') else ''} {a.get('evidence')}"
                for a in entry.get("assertions") or [] if a is not found
            ) or "(none)"
        )
        context = tree_context(family, node, term, negated, affected)
        if context:
            yield "from the PANTHER 19.0 tree (not in the listing):"
            yield from context
        if found is None:
            yield "LISTING: the tree listing has no assertion of this term on this node"
            continue
        facts = [f"{key}={found[key]}" for key in (
            "seeds", "seeds_resolved", "seed_branches", "node_branches", "seed_mrca", "seed_mrca_steps_below_node", "blocks", "date",
        ) if key in found]
        yield "assertion (listing): " + " | ".join(facts)
        yield "listing summary, by sentence (quote by number):"
        for number, sentence in enumerate(sentences(found["summary"]), 1):
            yield f"  [{number}] {sentence}"
        must = required_sentences({"kind": "node", "action": target["action"]}, found["summary"], assessment)
        if must:
            yield "MUST QUOTE AND ADDRESS: " + "; ".join(f"[{number}] {what}" for number, what in must)


def _key(row: dict[str, Any]) -> tuple[Any, ...]:
    """What identifies a row: gene, term and negation, or family, node, term and negation."""
    if row.get("family"):
        return row["family"], row["node"], row["term"], bool(row.get("negated"))
    return row["gene"], row["term"], bool(row.get("negated"))


#: Fields a reader's entry may carry into the run record.
READING_FIELDS = (
    "tree_reading", "quote_sentences", "tree_sentence", "false_claims", "false_claim_fields", "reason_replacement",
    "proposed_action", "failure_modes_add", "failure_modes_remove", "note",
)
NOT_READ = "the reader returned no entry for this row"
#: In a node listing, the sentence that stands against a TOO_DEEP assessment.
BRACKETING = "so the node is their common ancestor"


def join_readings(
    rows: list[dict[str, Any]], analysis: dict[str, Any], verification: dict[str, Any] | None
) -> list[dict[str, Any]]:
    """Give each planned row its reading and the verifier's check; a row without a reading says so.

    >>> planned = [{"gene": "human/A", "term": "GO:1", "negated": False, "kind": "overruled", "action": "REMOVE"},
    ...            {"gene": "human/A", "term": "GO:2", "negated": False, "kind": "overruled", "action": "REMOVE"}]
    >>> read = {"rows": [{"gene": "human/A", "term": "GO:1", "negated": False, "tree_reading": "SUPPORTS", "note": ""}]}
    >>> out = join_readings(planned, read, None)
    >>> [(row["term"], row["outcome"], row.get("outcome_detail", "")) for row in out]
    [('GO:1', 'pending', ''), ('GO:2', 'not_read', 'the reader returned no entry for this row')]
    >>> "note" in out[0], out[0]["tree_reading"]
    (False, 'SUPPORTS')
    """
    read = {_key(row): row for row in analysis.get("rows") or []}
    checked = {_key(row): row for row in (verification or {}).get("rows") or []}
    out: list[dict[str, Any]] = []
    for planned in rows:
        row = dict(planned)
        key = _key(row)
        reading = read.get(key)
        if reading is None:
            row["outcome"], row["outcome_detail"] = "not_read", NOT_READ
        else:
            for field in READING_FIELDS:
                if reading.get(field) not in (None, "", []):
                    row[field] = reading[field]
            if key in checked:
                fixed = mapping(checked[key].get("fixed"))
                row["verifier"] = {
                    "agrees": bool(checked[key].get("agrees")),
                    **({"problem": checked[key]["problem"]} if checked[key].get("problem") else {}),
                    **({"fixed": fixed} if one_paragraph(str(fixed.get("tree_sentence", ""))) else {}),
                }
            row["outcome"] = "pending"
        out.append(row)
    return out


def make_record(batch: str, analysis: dict[str, Any], verification: dict[str, Any] | None, date: str) -> dict[str, Any]:
    """Join the plan's rows with the analysts' readings and the verifier's checks."""
    return {"batch": batch, "read_on": date, "rows": join_readings(batch_rows(batch), analysis, verification)}


def run_path(batch: str) -> Path:
    """Where the record of one batch lives."""
    return RUNS / f"{batch}.yaml"


def dump(data: Any) -> str:
    """YAML for a run record or the plan."""
    return yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=110)


def quote_source(row: dict[str, Any]) -> tuple[str, str, str] | None:
    """The summary a row quotes from, the text of the file it is in, and that file's reference id."""
    if row.get("family"):
        family = row["family"]
        listing_path = family_paths(family)[1]
        found = listing_assertion(load(listing_path) or {}, row["node"], row["term"], row["negated"])[1]
        if found is None:
            return None
        return found["summary"], listing_path.read_text(encoding="utf-8"), f"file:interpro/panther/{family}/{family}-tree-nodes.yaml"
    extract_path = gene_paths(row["gene"])[1]
    in_extract = extract_rows(load(extract_path)).get((row["term"], row["negated"]))
    if in_extract is None:
        return None
    organism, name = row["gene"].split("/")
    return in_extract[1]["summary"], extract_path.read_text(encoding="utf-8"), f"file:{organism}/{name}/{name}-phylo.yaml"


def tree_reference(unit: str, release_name: str = "19.0") -> tuple[str, str]:
    """Reference id and title of a gene's tree extract or a family's node listing.

    >>> tree_reference("human/CIRBP")
    ('file:human/CIRBP/CIRBP-phylo.yaml', 'Placement of the IBA rows of CIRBP in the PANTHER 19.0 tree and family alignment')
    >>> tree_reference("PTHR48034")
    ('file:interpro/panther/PTHR48034/PTHR48034-tree-nodes.yaml', 'Nodes of the PTHR48034 PAINT slice in the PANTHER 19.0 tree')
    """
    if "/" in unit:
        organism, name = unit.split("/")
        return (
            f"file:{organism}/{name}/{name}-phylo.yaml",
            f"Placement of the IBA rows of {name} in the PANTHER {release_name} tree and family alignment",
        )
    return (
        f"file:interpro/panther/{unit}/{unit}-tree-nodes.yaml",
        f"Nodes of the {unit} PAINT slice in the PANTHER {release_name} tree",
    )


def tree_file_of(unit: str) -> Path:
    """The tree extract of a gene or the node listing of a family."""
    return gene_paths(unit)[1] if "/" in unit else family_paths(unit)[1]


def with_tree_reference(text: str, unit: str) -> tuple[str, str]:
    """``text`` with the unit's tree file listed under ``references``, and why not when it could not be.

    The second value is empty when the file is listed (or already was). A review without a
    block-style, non-empty ``references`` list keeps its text, and the reason comes back so
    that the caller can report it.
    """
    release_name = str((load(tree_file_of(unit)) or {}).get("panther_release") or "19.0")
    try:
        return add_reference(text, *tree_reference(unit, release_name)), ""
    except RowEditError as error:
        return text, str(error)


def matching_rows(document: dict[str, Any], row: dict[str, Any]) -> list[dict[str, Any]]:
    """The rows of a review that an edit for ``row`` would reach.

    For a gene review, the ``review`` of every IBA annotation on the term with the same
    negation; for a family review, every assessment of the node and term.

    >>> doc = {"existing_annotations": [
    ...     {"term": {"id": "GO:1"}, "evidence_type": "IBA", "review": {"action": "REMOVE"}},
    ...     {"term": {"id": "GO:1"}, "evidence_type": "IEA", "review": {"action": "ACCEPT"}},
    ...     {"term": {"id": "GO:1"}, "evidence_type": "IBA", "negated": True, "review": {"action": "ACCEPT"}}]}
    >>> matching_rows(doc, {"gene": "human/A", "term": "GO:1", "negated": False})
    [{'action': 'REMOVE'}]
    """
    if row.get("family"):
        return [
            item
            for item in document.get("node_assessments") or []
            if isinstance(item, dict)
            and item.get("node_id") == row["node"]
            and mapping(item.get("asserted_term")).get("id") == row["term"]
            and bool(item.get("negated")) == bool(row.get("negated"))
        ]
    return [
        mapping(item.get("review"))
        for item in document.get("existing_annotations") or []
        if isinstance(item, dict)
        and item.get("evidence_type") == "IBA"
        and mapping(item.get("term")).get("id") == row["term"]
        and bool(item.get("negated")) == bool(row.get("negated"))
    ]


def required_sentences(row: dict[str, Any], summary: str, review_row: dict[str, Any] | None = None) -> list[tuple[int, str]]:
    """The sentences of a tree file's summary that a reading of ``row`` has to quote: ``(number, what)``.

    For a gene row these are the sentences that stand against the verdict
    (:func:`ai_gene_review.validation.tree_evidence.adverse_sentences`), given the failure
    modes the review row carries. For a family assessment it is the sentence saying the
    seeds bracket the node, when the assessment is ``TOO_DEEP``.

    >>> text = "PTN1 GO:1 IBD: PAINT node PTN1 is a speciation node at LUCA. Seeds: 2 of 2 resolved. They sit in 2 of the 2 branches below the node, so the node is their common ancestor."
    >>> required_sentences({"kind": "node", "action": "TOO_DEEP"}, text)
    [(3, 'the seeds bracket the node, which is their common ancestor')]
    >>> required_sentences({"kind": "node", "action": "NEEDS_PRUNING"}, text)
    []
    """
    if row["kind"] == "node":
        if row.get("action") != "TOO_DEEP":
            return []
        return [
            (number, "the seeds bracket the node, which is their common ancestor")
            for number, sentence in enumerate(sentences(summary), 1)
            if BRACKETING in sentence
        ]
    modes = mapping(mapping(review_row).get("propagation_review")).get("failure_modes") or []
    kept = row["kind"] == "kept_under_loss"
    return [(number, what) for number, what, _ in adverse_sentences(summary, failure_modes=modes, kept=kept)]


def row_edit(
    row: dict[str, Any],
    reached: list[dict[str, Any]] | None = None,
    source: tuple[str, str, str] | None = None,
) -> RowEdit | str:
    """The edit a reading calls for, or the reason it is left for adjudication.

    ``reached`` holds the rows of the review the edit would reach (:func:`matching_rows`)
    and ``source`` the summary, file text and reference id of the tree file
    (:func:`quote_source`); both are looked up when not given. Where the verifier faults a
    reading but gives a corrected one that only quotes the row and adds a sentence, the
    corrected reading is used, whole: its own quotes, and none of the faulted reading's
    proposals.

    An edit is a quote plus a sentence, or a quote plus a corrected reason. Nothing else
    is applied: a proposed verdict or change of failure modes, and a contradicted claim
    that sits anywhere but in the reason, are a curator's to decide.
    """
    verifier = row.get("verifier")
    if verifier is not None and not verifier["agrees"]:
        fixed = mapping(verifier.get("fixed"))
        if fixed.get("tree_reading") not in ADDITIVE:
            return "the verifier disagrees with the reading"
        row = {
            **row, "tree_reading": fixed["tree_reading"], "tree_sentence": fixed.get("tree_sentence", ""),
            "quote_sentences": fixed.get("quote_sentences") or [], "proposed_action": "", "reason_replacement": "",
            "failure_modes_add": [], "failure_modes_remove": [], "false_claim_fields": [],
        }
    reading = row.get("tree_reading", "")
    if row["kind"] == "kept_under_loss":
        return "a kept row under a PAINT loss needs a decision on the loss, not a quote"
    if verifier is None and (row.get("flags") or row["kind"] == "node"):
        return "a row that must be verified was not checked by the verifier"
    if reading not in ADDITIVE and reading != "REASON_CONTRADICTED":
        return f"reading {reading or '(none)'} calls for a judgement the script does not apply"
    if reading == "REASON_CONTRADICTED" and verifier is None:
        return "a reason correction was not checked by the verifier"
    if row.get("proposed_action"):
        return "a change of verdict is proposed"
    modes = [*(f"add {mode}" for mode in row.get("failure_modes_add") or []), *(f"remove {mode}" for mode in row.get("failure_modes_remove") or [])]
    if modes:
        return f"a change of failure modes is proposed ({', '.join(modes)}), which a curator decides"
    if reached is not None and len(reached) != 1:
        return (
            f"{len(reached)} rows of the review match this term and an edit would reach all of them"
            if reached else "no row of the review matches this term any more"
        )
    review_row = reached[0] if reached else {}
    replacement = one_paragraph(row.get("reason_replacement", "")) if reading == "REASON_CONTRADICTED" else ""
    if reading == "REASON_CONTRADICTED":
        fields = [str(field) for field in row.get("false_claim_fields") or []]
        if not fields:
            return "the reading does not say which field holds the contradicted claim"
        elsewhere = sorted(set(fields) - {"reason"})
        if elsewhere:
            return f"the contradicted claim is in {', '.join(elsewhere)}, which the script does not rewrite"
        reason_key = "assessment_reason" if row["kind"] == "node" else "reason"
        if reached is not None and not one_paragraph(str(review_row.get(reason_key) or "")):
            return "the row has no reason to correct"
        if len(replacement) < 80:
            return "a reason correction without a replacement reason"
    sentence = one_paragraph(row.get("tree_sentence", ""))
    if len(sentence) < 40:
        return "no sentence on what the tree shows"
    source = source or quote_source(row)
    if source is None:
        return "the tree file has no entry for this row"
    summary, source_text, reference = source
    chosen = [number for number in row.get("quote_sentences") or [] if isinstance(number, int)]
    if len(sentences(summary)) > 1 and not set(chosen) - {1}:
        return "the reading quotes only the sentence that names the term and the node"
    required = required_sentences(row, summary, review_row)
    unquoted = [what for number, what in required if number not in chosen]
    if unquoted:
        return "the reading does not quote what stands against the verdict: " + "; ".join(unquoted)
    if required and verifier is None:
        # The quote can be checked here; whether the sentence faces the fact is the verifier's to say.
        return "a row whose tree file has a sentence against the verdict was not checked by the verifier"
    quotes = quotes_from(summary, chosen)
    if not quotes or row["term"] not in quotes[0] or any(quote not in source_text for quote in quotes):
        return "the quotes are not verbatim parts of the tree file"
    return RowEdit(
        row["term"],
        negated=row["negated"],
        node_id=row.get("node", ""),
        add_support=tuple((reference, quote) for quote in quotes),
        append_reason="" if replacement else sentence,
        replace_reason=replacement or None,
    )


def _run(*command: str) -> tuple[int, str]:
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=False)
    return result.returncode, result.stdout + result.stderr


def validate(review_path: Path) -> tuple[bool, str]:
    """Validate one edited review: ``(valid, the validators' output)``.

    A gene review goes through the gene-review validator. A family review goes through
    the schema, the quote check and the residue and node checks, as `just
    validate-families` runs them.
    """
    relative = str(review_path.relative_to(ROOT))
    if relative.startswith("genes/"):
        code, output = _run(sys.executable, "-m", "ai_gene_review.cli", "validate", relative)
        return code == 0 and "✓ Valid" in output, output
    linkml = str(Path(sys.executable).with_name("linkml-validate"))
    steps = [
        (linkml, "--schema", "src/ai_gene_review/schema/family_review.yaml", "--target-class", "FamilyReview", relative),
        (sys.executable, "-m", "ai_gene_review.validation.quote_check", relative),
        (sys.executable, "-m", "ai_gene_review.validation.family_residue_validator", relative),
    ]
    outputs = []
    for step in steps:
        code, output = _run(*step)
        outputs.append(output)
        if code != 0:
            return False, "ERROR in " + " ".join(step[1:4]) + "\n" + output
    return True, "\n".join(outputs)


def validate_history(paths: list[Path]) -> tuple[bool, str]:
    """Check scaffolded history records against the history schema, as `just validate-history` does."""
    if not paths:
        return True, ""
    linkml = str(Path(sys.executable).with_name("linkml-validate"))
    code, output = _run(
        linkml, "--schema", "src/ai_gene_review/schema/history.yaml", "--target-class", "HistoryRecord",
        *(str(path.relative_to(ROOT)) for path in paths),
    )
    return code == 0, output


def unit_of(row: dict[str, Any]) -> str:
    """The gene (``org/GENE``) or family a row belongs to."""
    return row.get("family") or row["gene"]


def review_path_of(unit: str) -> Path:
    """The review file of a gene or a family."""
    return gene_paths(unit)[0] if "/" in unit else family_paths(unit)[0]


def _new_history() -> Any:
    """The history scaffolder's module (a script, so it is loaded by path)."""
    spec = importlib.util.spec_from_file_location("new_history", ROOT / "scripts" / "new_history.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_history(scaffolder: Any, arguments: list[str]) -> Path:
    """Scaffold one history record and return its path (the scaffolder prints it last)."""
    captured = io.StringIO()
    with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(io.StringIO()):
        scaffolder.main(arguments)
    path = Path(captured.getvalue().strip().splitlines()[-1])
    return path if path.is_absolute() else ROOT / path


READING_MEANS = {
    "SUPPORTS": "the tree agrees with the stated reason",
    "NOT_A_TREE_ARGUMENT": "the verdict rests on evidence the tree does not speak to, and the tree contradicts nothing stated",
    "PAINT_ALREADY_REMOVED": "PAINT has itself removed the term on the path to the gene",
}
UNSHARED = (
    "Some rows of this review shared a supported_by list through a YAML alias. The list was written out in "
    "full in each of them so that the new quotes go to one row only; the content of the other rows is unchanged."
)


def history_details(unit: str, rows: list[dict[str, Any]], unshared: bool = False) -> str:
    """What was done to one review, for its history record.

    An added sentence is reported as added; a corrected reason as rewritten, with the claims
    the tree contradicted. ``unshared`` says that shared ``supported_by`` lists were written
    out, which changes the text of rows the edit was not for.

    >>> row = {"term": "GO:1", "action": "REMOVE", "tree_reading": "REASON_CONTRADICTED",
    ...        "false_claims": ["seeds are paralogs: the tree gives 2 orthologs"], "tree_sentence": "x"}
    >>> print(history_details("human/A", [row]).splitlines()[2])
    - GO:1 (REMOVE): the reason made a claim the tree contradicts (seeds are paralogs: the tree gives 2 orthologs). The reason was rewritten to correct it; the rest of its argument is kept.
    >>> row = {"term": "GO:2", "action": "REMOVE", "tree_reading": "SUPPORTS", "tree_sentence": "In the tree the seeds are paralogs."}
    >>> print(history_details("human/A", [row]).splitlines()[2])
    - GO:2 (REMOVE): the tree agrees with the stated reason. Added to the reason: In the tree the seeds are paralogs.
    """
    if "/" in unit:
        organism, name = unit.split("/")
        lines = [
            f"Re-read of the overruled IBA rows against the PANTHER 19.0 tree and family alignment "
            f"({name}-phylo.yaml, from `just phylo {organism} {name}`). An agent read each row's verdict "
            "and reasons next to the extract's facts for the same row; a second agent checked every "
            "correction and a sample of the rest. Verdicts are unchanged.",
            "",
        ]
        source = "its own extract"
    else:
        lines = [
            f"Re-read of the node assessments that dispute a PAINT placement against the PANTHER 19.0 "
            f"tree ({unit}-tree-nodes.yaml, from `just phylo-family {unit}`). An agent read each "
            "assessment next to the listing's facts for the same node and term; a second agent "
            "checked each reading. Assessments are unchanged.",
            "",
        ]
        source = "the family's node listing"
    for row in rows:
        if row.get("outcome_detail") == CORRECTED_BY_VERIFIER:
            row = {**row, **row["verifier"]["fixed"]}
        where = f"{row['node']} " if row.get("node") else ""
        head = f"- {where}{row['term']} ({row['action']}): "
        if row["tree_reading"] == "REASON_CONTRADICTED":
            claims = "; ".join(one_paragraph(str(claim)) for claim in row.get("false_claims") or [])
            lines.append(
                f"{head}the reason made a claim the tree contradicts{f' ({claims})' if claims else ''}. "
                "The reason was rewritten to correct it; the rest of its argument is kept."
            )
        else:
            lines.append(f"{head}{READING_MEANS[row['tree_reading']]}. Added to the reason: {one_paragraph(row.get('tree_sentence', ''))}")
    lines += [
        "",
        f"Each row now quotes {source} in supported_by; the quotes were assembled from the "
        "file's sentences by projects/IBA_REVIEW/tree-rereview/tree_rereview.py and checked "
        "verbatim. The file is listed under references. The review validates after the edit.",
    ]
    if unshared:
        lines += ["", UNSHARED]
    return "\n".join(lines)


def history_slug(family: str, root: Path = ROOT) -> str:
    """The history folder of a family review: the one that already holds its records, where there is one.

    Family reviews have history under two names, ``PTHR12345`` and ``PTHR12345-family-review``.
    A new record goes where main already keeps the review's history, so that a reader finds
    one folder; the bare name is used only for a family that has no such folder.
    """
    preferred = f"{family}-family-review"
    return preferred if (root / "history" / "other" / preferred).is_dir() else family


def history_arguments(unit: str, applied: list[dict[str, Any]], pr: str = "", unshared: bool = False) -> list[str]:
    """Arguments for the history scaffolder for one changed review."""
    count = f"{len(applied)} {'row' if len(applied) == 1 else 'rows'}"
    if "/" in unit:
        organism, name = unit.split("/")
        target = ["--kind", "gene", "--organism", organism, "--slug", name, "--sections", "existing_annotations"]
        summary = f"Re-read {count} of overruled IBA annotation against the PANTHER tree; extract quoted"
    else:
        target = [
            "--kind", "other", "--slug", history_slug(unit), "--path", f"interpro/panther/{unit}/{unit}-review.yaml",
            "--sections", "node_assessments",
        ]
        summary = f"Re-read {count} of disputed node placement against the PANTHER tree; node listing quoted"
    return [
        *target, "--event", "REVIEW", "--outcome", "changed", "--agent-tool", "claude-code",
        *(["--pr", pr] if pr else []),
        "--summary", summary, "--details", history_details(unit, applied, unshared),
    ]


CORRECTED_BY_VERIFIER = "applied as corrected by the verifier"
#: Key of a run record: reviews whose tree file could not be listed under ``references``.
NOT_LISTED = "tree_file_not_listed_under_references"


def failed_units(results: dict[str, tuple[bool, str]]) -> dict[str, str]:
    """The units whose review no longer validates, each with the first error reported.

    >>> failed_units({"human/A": (True, "ok"), "human/B": (False, "x\\n  ERROR: bad quote\\n")})
    {'human/B': 'ERROR: bad quote'}
    """
    return {unit: _first_error(output) for unit, (valid, output) in results.items() if not valid}


def undo_applied(record: dict[str, Any], unit: str, rows: list[dict[str, Any]], why: str) -> None:
    """Bookkeeping for a review that was put back as it was: nothing in the record may say it was edited.

    Its rows go to adjudication with the validator's error, and the review is no longer
    reported as one whose tree file could not be listed, since no edit of it remains.

    >>> record = {NOT_LISTED: {"human/A": "no references list", "human/B": "no references list"}}
    >>> rows = [{"term": "GO:1", "outcome": "applied", "outcome_detail": CORRECTED_BY_VERIFIER}]
    >>> undo_applied(record, "human/A", rows, "ERROR: bad quote")
    >>> rows[0]["outcome"], rows[0]["outcome_detail"]
    ('adjudicate', 'edit undone, the review no longer validated: ERROR: bad quote')
    >>> record
    {'tree_file_not_listed_under_references': {'human/B': 'no references list'}}
    """
    for row in rows:
        row["outcome"], row["outcome_detail"] = "adjudicate", f"edit undone, the review no longer validated: {why}"
    listed = mapping(record.get(NOT_LISTED))
    listed.pop(unit, None)
    if not listed:
        record.pop(NOT_LISTED, None)


def forget_added_quotes(rows: list[dict[str, Any]]) -> None:
    """Take ``quotes_added`` off the rows of a review whose completed quotes were put back.

    >>> rows = [{"term": "GO:1", "quotes_added": [4]}, {"term": "GO:2"}]
    >>> forget_added_quotes(rows)
    >>> rows
    [{'term': 'GO:1'}, {'term': 'GO:2'}]
    """
    for row in rows:
        row.pop("quotes_added", None)


def apply_batch(batch: str, jobs: int = 4, pr: str = "") -> Counter[str]:
    """Make the edits of one batch record, validate, write history, update the record."""
    path = run_path(batch)
    record = load(path)
    by_gene: dict[str, list[dict[str, Any]]] = {}
    for row in record["rows"]:
        if row.get("outcome") == "pending":
            by_gene.setdefault(unit_of(row), []).append(row)
    originals: dict[str, str] = {}
    for gene, rows in by_gene.items():
        review_path = review_path_of(gene)
        text = originals[gene] = review_path.read_text(encoding="utf-8")
        for row in rows:
            edit = row_edit(row, matching_rows(yaml.load(text, Loader=Loader) or {}, row))
            if isinstance(edit, str):
                row["outcome"], row["outcome_detail"] = "adjudicate", edit
                continue
            try:
                text = apply_row_edits(text, [edit])
            except RowEditError as error:
                row["outcome"], row["outcome_detail"] = "adjudicate", f"edit refused: {error}"
                continue
            row["outcome"] = "applied"
            if row.get("verifier") and not row["verifier"]["agrees"]:
                row["outcome_detail"] = CORRECTED_BY_VERIFIER
        if text != originals[gene]:
            text, unlisted = with_tree_reference(text, gene)
            if unlisted:
                record.setdefault(NOT_LISTED, {})[gene] = unlisted
            review_path.write_text(text, encoding="utf-8")
    changed = [gene for gene, rows in by_gene.items() if any(row["outcome"] == "applied" for row in rows)]
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = dict(zip(changed, pool.map(lambda gene: validate(review_path_of(gene)), changed)))
    scaffolder = _new_history()
    records: list[Path] = []
    for gene in changed:
        valid, output = results[gene]
        applied = [row for row in by_gene[gene] if row["outcome"] == "applied"]
        if not valid:
            review_path_of(gene).write_text(originals[gene], encoding="utf-8")
            undo_applied(record, gene, applied, _first_error(output))
            continue
        edited = review_path_of(gene).read_text(encoding="utf-8")
        unshared = alias_count(edited) < alias_count(originals[gene])
        document = yaml.load(edited, Loader=Loader) or {}
        for row in applied:
            # the record vouches for the row as the edit left it
            row["row_digest"] = row_digest(matching_rows(document, row)[0], bool(row.get("family")))
        records.append(write_history(scaffolder, history_arguments(gene, applied, pr, unshared)))
    path.write_text(dump(record), encoding="utf-8")
    valid, output = validate_history(records)
    if not valid:
        raise SystemExit(f"history records of batch {batch} do not validate:\n{output}")
    return Counter(row["outcome"] for row in record["rows"])


def cites(value: Any, reference: str) -> bool:
    """True when any ``reference_id`` inside ``value`` is ``reference``.

    >>> cites({"a": [{"supported_by": [{"reference_id": "file:x", "supporting_text": "t"}]}]}, "file:x")
    True
    >>> cites({"references": [{"id": "file:x"}]}, "file:x")
    False
    """
    if isinstance(value, dict):
        return value.get("reference_id") == reference or any(cites(item, reference) for item in value.values())
    if isinstance(value, list):
        return any(cites(item, reference) for item in value)
    return False


def list_tree_references(pr: str = "", jobs: int = 4) -> tuple[list[str], dict[str, str]]:
    """List under ``references`` the tree file that a review's rows quote, wherever it is not listed yet.

    Reviews list the file sources they cite; the rows that quote a tree extract or node
    listing were written before this script added the entry itself. Returns the units
    changed, and the units left as they were with the reason: no reference list to add
    to, or a review that no longer validated with the entry and was put back.
    """
    units = sorted(
        str(path.parent.relative_to(ROOT / "genes")) for path in (ROOT / "genes").glob("*/*/*-phylo.yaml")
    ) + sorted(path.parent.name for path in (ROOT / "interpro" / "panther").glob("*/*-tree-nodes.yaml"))
    originals: dict[str, str] = {}
    skipped: dict[str, str] = {}
    for unit in units:
        review_path = review_path_of(unit)
        if not review_path.exists():
            continue
        text = review_path.read_text(encoding="utf-8")
        reference = tree_reference(unit)[0]
        if reference not in text or not cites(yaml.load(text, Loader=Loader), reference):
            continue
        new, unlisted = with_tree_reference(text, unit)
        if unlisted:
            skipped[unit] = unlisted
        elif new != text:
            originals[unit] = text
            review_path.write_text(new, encoding="utf-8")
    changed = list(originals)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = dict(zip(changed, pool.map(lambda unit: validate(review_path_of(unit)), changed)))
    scaffolder = _new_history()
    written: list[Path] = []
    failed = failed_units(results)
    for unit in list(changed):
        if unit in failed:
            review_path_of(unit).write_text(originals[unit], encoding="utf-8")
            skipped[unit] = "put back: the review no longer validated with the entry: " + failed[unit]
            changed.remove(unit)
            continue
        name = tree_file_of(unit).name
        target = (
            ["--kind", "gene", "--organism", unit.split("/")[0], "--slug", unit.split("/")[1], "--sections", "references"]
            if "/" in unit else
            ["--kind", "other", "--slug", unit, "--path", f"interpro/panther/{unit}/{unit}-review.yaml", "--sections", "references"]
        )
        written.append(write_history(scaffolder, [
            *target, "--event", "EDIT", "--outcome", "changed", "--agent-tool", "claude-code", *(["--pr", pr] if pr else []),
            "--summary", "List the tree file the review quotes under references",
            "--details", (
                f"Rows of this review quote {name} in supported_by. The file is now listed under the top-level "
                "references, as the other file sources the review cites are. Nothing else changed."
            ),
        ]))
    valid, output = validate_history(written)
    if not valid:
        raise SystemExit(f"history records do not validate:\n{output}")
    return changed, skipped


def _first_error(output: str) -> str:
    """The first line of a validator's output that reports an error, shortened."""
    line = next((line.strip() for line in output.splitlines() if "ERROR" in line or "✗" in line), "no longer validates")
    return line[:300]


#: The fields of a review row that a reading depends on. A change in any of them after the
#: reading means the row has to be read again; a quote that someone else adds does not.
VOUCHED_FIELDS = {
    True: ("assessment", "assessment_reason", "affected_subfamilies", "proposed_action", "seeds"),
    False: ("action", "reason", "summary", "propagation_review", "proposed_replacement_terms"),
}
#: The tree file a row of each kind quotes.
TREE_FILE_SUFFIX = {True: "-tree-nodes.yaml", False: "-phylo.yaml"}


def _settled(value: Any) -> Any:
    """``value`` with the white space of every string in it collapsed, so that re-wrapping is no change."""
    if isinstance(value, str):
        return one_paragraph(value)
    if isinstance(value, dict):
        return {str(key): _settled(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_settled(item) for item in value]
    return value


def row_digest(review_row: dict[str, Any], family: bool) -> str:
    """Digest of the fields of a review row that a reading of it depends on (:data:`VOUCHED_FIELDS`).

    An applied row's record carries the digest of the row as it was when the edit was made
    or last checked. The record vouches for that row and no other: when the verdict, the
    reason or another of those fields changes, by a merge or by anyone, the digests differ
    and :func:`applied_row_problems` names the row until it has been read again.

    >>> row = {"action": "REMOVE", "reason": "Seeds are paralogs.  In the tree\\nthey are."}
    >>> row_digest(row, family=False) == row_digest({**row, "reason": "Seeds are paralogs. In the tree they are."}, family=False)
    True
    >>> row_digest(row, family=False) == row_digest({**row, "action": "MODIFY"}, family=False)
    False
    """
    picked = {name: _settled(review_row.get(name)) for name in VOUCHED_FIELDS[family]}
    text = json.dumps(picked, sort_keys=True, ensure_ascii=False, default=str)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def changed_fields(before: dict[str, Any] | None, after: dict[str, Any] | None, family: bool) -> list[str]:
    """The fields a reading depends on, and ``supported_by``, that differ between two versions of a review row.

    >>> changed_fields({"action": "REMOVE", "reason": "a  b"}, {"action": "MODIFY", "reason": "a b"}, family=False)
    ['action']
    >>> changed_fields({"action": "REMOVE"}, None, family=False)
    ['(the row is gone)']
    """
    if before is None or after is None:
        return ["(the row is gone)" if after is None else "(the row is new)"]
    return [
        name
        for name in (*VOUCHED_FIELDS[family], "supported_by")
        if _settled(before.get(name)) != _settled(after.get(name))
    ]


def applied_text(row: dict[str, Any]) -> str:
    """The text the script put into the reason of an applied row, as one paragraph.

    The three cases of :func:`row_edit`: the verifier's own sentence where it faulted the
    reading and its corrected reading was applied, the corrected reason where the reading
    was a contradiction, and otherwise the reader's sentence.

    >>> applied_text({"tree_sentence": "In the tree the  seeds\\n are paralogs."})
    'In the tree the seeds are paralogs.'
    >>> applied_text({"tree_reading": "REASON_CONTRADICTED", "tree_sentence": "Four are.", "reason_replacement": "The seeds differ. Four are."})
    'The seeds differ. Four are.'
    >>> faulted = {"agrees": False, "fixed": {"tree_reading": "SUPPORTS", "tree_sentence": "Four of five are."}}
    >>> applied_text({"tree_sentence": "All five are.", "verifier": faulted, "outcome_detail": CORRECTED_BY_VERIFIER})
    'Four of five are.'
    """
    if row.get("outcome_detail") == CORRECTED_BY_VERIFIER:
        return one_paragraph(str(mapping(mapping(row.get("verifier")).get("fixed")).get("tree_sentence") or ""))
    if row.get("tree_reading") == "REASON_CONTRADICTED":
        return one_paragraph(str(row.get("reason_replacement") or ""))
    return one_paragraph(str(row.get("tree_sentence") or ""))


def applied_row_problems(row: dict[str, Any], document: dict[str, Any]) -> list[str]:
    """What is wrong with an applied row, given its review as committed: an empty list when nothing is.

    The row has to match exactly one row of the review, carry the verdict that was read,
    quote its tree file, hold the text its record says was applied (:func:`applied_text`)
    unless a ``correction`` says how it was changed by hand, and be the row the record
    vouches for (:func:`row_digest`).
    """
    family = bool(row.get("family"))
    reached = matching_rows(document, row)
    if len(reached) != 1:
        return [f"{len(reached)} rows of the review match"]
    review_row = reached[0]
    problems = []
    verdict = review_row.get("assessment" if family else "action")
    if verdict != row.get("action"):
        problems.append(f"the verdict is {verdict}, and {row.get('action')} was read")
    quoted = [str(item.get("reference_id", "")) for item in review_row.get("supported_by") or [] if isinstance(item, dict)]
    if not any(reference.endswith(TREE_FILE_SUFFIX[family]) for reference in quoted):
        problems.append("the row does not quote its tree file")
    text = applied_text(row)
    reason = one_paragraph(str(review_row.get("assessment_reason" if family else "reason") or ""))
    if not row.get("correction") and (not text or text not in reason):
        problems.append(
            "the text the record says was applied is not in the reason, and the record has no `correction` that says "
            "how the row was changed by hand"
        )
    if not row.get("row_digest"):
        problems.append("the record has no digest of the row it vouches for")
    elif row_digest(review_row, family) != row["row_digest"]:
        problems.append(
            "the row is not the row this record vouches for: its verdict, reason or another field a reading depends on "
            "has changed since; read it against the tree file again and record that (`vouch`)"
        )
    return problems


def applied_problems(runs: Path = RUNS) -> dict[str, list[str]]:
    """Every applied row of the run records that has a problem (:func:`applied_row_problems`), by a label of the row."""
    documents: dict[str, dict[str, Any]] = {}
    found: dict[str, list[str]] = {}
    for path in sorted(runs.glob("*.yaml")):
        record = load(path)
        for row in record["rows"]:
            if row.get("outcome") != "applied":
                continue
            unit = unit_of(row)
            if unit not in documents:
                documents[unit] = yaml.load(review_path_of(unit).read_text(encoding="utf-8"), Loader=Loader) or {}
            problems = applied_row_problems(row, documents[unit])
            if problems:
                found[" ".join(part for part in (record["batch"], unit, row.get("node", ""), row["term"]) if part)] = problems
    return found


IN_FLIGHT_ON = "claude/gifted-clarke-b11rqv"
"""The branch on which the re-read is merged with main until it lands.

While that branch is under test, an applied row that is no longer the row its record
vouches for fails the test suite (:func:`in_flight`): merges with main are what alters
such rows, and a failing test is how a merge by another agent is seen. Anywhere else the
comparison fails nothing. Once the re-read has landed, later edits of these reviews are
main's ordinary work, and a test that failed on them would stop every pull request that
touches one of the rows. ``check`` reports the rows at any time, and a later round of the
re-read starts from its list and names its own branch here.
"""


def branch_under_test(checked_out: str, environ: Mapping[str, str]) -> str:
    """The branch a checkout stands for, or ``""`` when it stands for none.

    A checkout of a named branch stands for that branch, whatever event the workflow
    ran on: a push to main checks out main, and a merge-queue run checks out the queue's
    own branch (``gh-readonly-queue/<base>/pr-<n>-<sha>``). CI tests a pull request on a
    detached checkout of its merge commit and names the pull request's head branch in
    ``GITHUB_HEAD_REF``. A detached checkout with no pull request named stands for none.

    >>> branch_under_test("claude/some-branch", {})
    'claude/some-branch'
    >>> branch_under_test("HEAD", {"GITHUB_HEAD_REF": "claude/some-branch"})
    'claude/some-branch'
    >>> branch_under_test("main", {"GITHUB_HEAD_REF": "claude/some-branch"})
    'main'
    >>> branch_under_test("gh-readonly-queue/main/pr-1-0a1b2c", {})
    'gh-readonly-queue/main/pr-1-0a1b2c'
    >>> branch_under_test("HEAD", {})
    ''
    """
    if checked_out and checked_out != "HEAD":
        return checked_out
    return environ.get("GITHUB_HEAD_REF", "")


def in_flight(checked_out: str | None = None, environ: Mapping[str, str] | None = None) -> bool:
    """Whether the checkout under test is the branch the re-read is in flight on (:data:`IN_FLIGHT_ON`).

    With no arguments the checked-out branch is asked of git and the environment is the
    process's own. A checkout that git cannot name, with no pull request named either, is
    in flight nowhere.

    >>> in_flight(IN_FLIGHT_ON, {})
    True
    >>> in_flight("main", {"GITHUB_HEAD_REF": IN_FLIGHT_ON})
    False
    """
    if checked_out is None:
        done = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=False)
        checked_out = done.stdout.strip() if done.returncode == 0 else ""
    return branch_under_test(checked_out, os.environ if environ is None else environ) == IN_FLIGHT_ON


def _git_show(revision: str, path: str) -> str | None:
    """The text of a file at a revision, or ``None`` when the revision does not have it."""
    done = subprocess.run(["git", "show", f"{revision}:{path}"], cwd=ROOT, capture_output=True, text=True, check=False)
    return done.stdout if done.returncode == 0 else None


def changed_between(base: str, main: str, runs: Path = RUNS) -> list[dict[str, Any]]:
    """Rows of the run records whose review row differs between two revisions, with the fields that differ.

    Run it at a merge with the merge base and main's tip: an applied row main changed has
    to be read again before its edit is kept or given up, and so has a row that was
    already left to main or to a curator and that main changed once more.
    """
    names = subprocess.run(
        ["git", "diff", "--name-only", base, main], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split("\n")
    touched = set(names)
    versions: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {}
    found = []
    for path in sorted(runs.glob("*.yaml")):
        record = load(path)
        for row in record["rows"]:
            unit = unit_of(row)
            relative = str(review_path_of(unit).relative_to(ROOT))
            if relative not in touched:
                continue
            if unit not in versions:
                old, new = _git_show(base, relative), _git_show(main, relative)
                versions[unit] = (
                    yaml.load(old, Loader=Loader) or {} if old else {},
                    yaml.load(new, Loader=Loader) or {} if new else {},
                )
            before, after = (matching_rows(document, row) for document in versions[unit])
            family = bool(row.get("family"))
            fields = (
                [f"({len(before)} rows at the base, {len(after)} on main)"]
                if len(before) != 1 or len(after) != 1
                else changed_fields(before[0], after[0], family)
            )
            if fields:
                found.append({
                    "batch": record["batch"], "unit": unit, "node": row.get("node", ""), "term": row["term"],
                    "outcome": row.get("outcome", ""), "fields": fields,
                    "main_text_read": str(row.get("main_text_read") or "")[:10],
                })
    return found


def vouch(batch: str, unit: str, term: str, node: str, date: str, changed: str, read: str) -> str:
    """Record that a kept row main changed has been read again, and vouch for the row as it now is.

    ``changed`` says what main changed and ``read`` what the reading of main's present text
    against the tree file found (``agrees: ...``). The row has to be applied and free of
    every other problem; its digest is then the committed row's.
    """
    path = run_path(batch)
    record = load(path)
    hits = [
        row for row in record["rows"]
        if unit_of(row) == unit and row["term"] == term and (not node or row.get("node") == node)
    ]
    if len(hits) != 1:
        raise SystemExit(f"{len(hits)} rows of {batch} match {unit} {node} {term}")
    row = hits[0]
    if row.get("outcome") != "applied":
        raise SystemExit("only an applied row is vouched for; a row left to main records main_text_read")
    value = f"{date}: {read}"
    if not main_text_finding({"main_text_read": value}):
        raise SystemExit("--read has to start with agrees:, silent: or contradicted:, and the date has to be YYYY-MM-DD")
    document = yaml.load(review_path_of(unit).read_text(encoding="utf-8"), Loader=Loader) or {}
    row["row_digest"] = row_digest(matching_rows(document, row)[0], bool(row.get("family")))
    others = [problem for problem in applied_row_problems(row, document)]
    if others:
        raise SystemExit("; ".join(others))
    row["changed_on_main"] = f"{date}: {changed}" if not changed[:4].isdigit() else changed
    row["main_text_read"] = value
    path.write_text(dump(record), encoding="utf-8")
    return f"{batch} {unit} {node} {term}: vouched for, digest {row['row_digest']}"


WORKLIST = HERE / "needs-curator.yaml"
WORKLIST_FIELDS = (
    "action", "tree_reading", "outcome", "outcome_detail", "changed_on_main", "main_text_read", "proposed_action",
    "failure_modes_add", "failure_modes_remove", "false_claims", "note", "correction",
)

#: What a work-list entry says about an applied row kept under a text main had changed.
KEPT_FIELDS = ("changed_on_main", "main_text_read")


#: Start of the ``outcome_detail`` of a row whose review changed on main after it was read.
NOT_REAPPLIED = "not re-applied when main was merged"


def needs_new_reading(row: dict[str, Any]) -> bool:
    """True for a row left to a curator whose review changed on main after it was read.

    Either its edit was not carried over at a merge (``outcome_detail`` starts with
    :data:`NOT_REAPPLIED`), or it was already waiting for a curator when main rewrote it
    (``changed_on_main`` says what changed; ``outcome_detail`` keeps why it was left).
    What the record holds for such a row (action, reading, sentence, note) describes the
    review as it was read and may no longer describe the committed one.

    >>> needs_new_reading({"outcome": "adjudicate", "outcome_detail": NOT_REAPPLIED + ": the review changed on main after the reading"})
    True
    >>> needs_new_reading({"outcome": "adjudicate", "outcome_detail": "the verifier disagrees with the reading"})
    False
    >>> needs_new_reading({"outcome": "adjudicate", "outcome_detail": "the verifier disagrees with the reading",
    ...                    "changed_on_main": "2026-11-22: main changed the verdict from REMOVE to MODIFY"})
    True
    """
    if row.get("outcome") != "adjudicate":
        return False
    return str(row.get("outcome_detail", "")).startswith(NOT_REAPPLIED) or bool(row.get("changed_on_main"))


#: What a reading of main's present text against the tree file may find, for a row given up to main.
MAIN_TEXT_FINDINGS = ("agrees", "silent", "contradicted")
_MAIN_TEXT_READ = re.compile(rf"\d{{4}}-\d{{2}}-\d{{2}}: ({'|'.join(MAIN_TEXT_FINDINGS)}): \S")


def main_text_finding(row: dict[str, Any]) -> str:
    """What main's present text was found to do with the tree file, for a row given up to main.

    A row that main changed after it was read is taken as on main, and the sentence and the
    quotes of the re-read go. Before they go, main's text is read against the row's tree
    file, and ``main_text_read`` records the date, the finding and what was read:
    ``agrees`` (nothing the text states that bears on its present verdict is contradicted
    by the tree file, and it leaves out no fact that stands against that verdict),
    ``silent`` (it leaves out such a fact that the given-up sentence carried) or
    ``contradicted`` (it states something the tree file contradicts, and the verdict or
    what it asks for rests on that; such a row is corrected by hand before the merge is
    pushed, as a contradiction left by the script is, so that it is applied again and no
    longer here). A slip that does not bear on the verdict, such as a leaf count that is
    off by one, is noted in the record and does not change the finding.
    Returns ``""`` for a row without the record, or with one that does not say when it was
    read and which of the three was found: the reading has not been done.

    >>> main_text_finding({"main_text_read": "2026-11-23: silent: the text does not say that the gene is itself a seed"})
    'silent'
    >>> main_text_finding({"main_text_read": "2026-11-23: agrees: the verdict is now MODIFY"})
    'agrees'
    >>> main_text_finding({"main_text_read": "the text looks fine"})
    ''
    >>> main_text_finding({})
    ''
    """
    found = _MAIN_TEXT_READ.match(str(row.get("main_text_read") or ""))
    return found.group(1) if found else ""


def kept_over_main_change(row: dict[str, Any]) -> bool:
    """True for an applied row whose review row main changed after the reading, with the edit kept.

    A merge can keep the sentence and the quotes of such a row under main's new text. The
    text above the sentence is then one nobody read against the tree file, so the row
    records what main changed (``changed_on_main``) and what a reading of main's present
    text found (``main_text_read``), as a row given up to main does.

    >>> kept_over_main_change({"outcome": "applied", "changed_on_main": "2026-11-23: main named a target node"})
    True
    >>> kept_over_main_change({"outcome": "applied"})
    False
    """
    return row.get("outcome") == "applied" and bool(row.get("changed_on_main"))


def _contradiction_left(row: dict[str, Any]) -> bool:
    """A contradiction was read, nothing was edited, and the review is still the one that was read."""
    return row.get("tree_reading") == "REASON_CONTRADICTED" and row.get("outcome") == "adjudicate" and not needs_new_reading(row)


def standing_contradictions(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rows whose reading of a contradiction the verifier accepted whole, and that were not edited.

    The reading is ``REASON_CONTRADICTED``, the verifier agreed with it, drafted correction
    included, and no edit was made, usually because the claim is also outside the reason,
    which is all the script rewrites. What the script may rewrite does not decide whether
    a statement known to be false stays in a review: such a row is corrected by hand
    before the batch is pushed, and its ``correction`` says what was done. A row whose
    review changed on main after the reading is not counted: it needs a new reading.

    >>> agreed = {"agrees": True}
    >>> left = {"term": "GO:1", "tree_reading": "REASON_CONTRADICTED", "outcome": "adjudicate", "verifier": agreed}
    >>> done = {"term": "GO:2", "tree_reading": "REASON_CONTRADICTED", "outcome": "applied", "verifier": agreed}
    >>> [row["term"] for row in standing_contradictions([left, done])]
    ['GO:1']
    """
    return [row for row in rows if _contradiction_left(row) and mapping(row.get("verifier")).get("agrees") is True]


def disputed_contradictions(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rows on which a contradiction was read, nothing was edited, and no agreed correction exists.

    The verifier faulted the reading or its drafted correction (or never saw the row).
    Often it accepted the finding and faulted only the draft, and then the review still
    states something the tree contradicts; ``verifier.problem`` says which. These rows
    need a new reading, so they are counted apart from :func:`standing_contradictions`,
    which a zero count would otherwise seem to cover.

    >>> faulted = {"term": "GO:1", "tree_reading": "REASON_CONTRADICTED", "outcome": "adjudicate",
    ...            "verifier": {"agrees": False, "problem": "the finding holds; the draft overstates"}}
    >>> agreed = {"term": "GO:2", "tree_reading": "REASON_CONTRADICTED", "outcome": "adjudicate", "verifier": {"agrees": True}}
    >>> [row["term"] for row in disputed_contradictions([faulted, agreed])]
    ['GO:1']
    """
    return [row for row in rows if _contradiction_left(row) and mapping(row.get("verifier")).get("agrees") is not True]


def row_name(batch: str, row: dict[str, Any]) -> dict[str, Any]:
    """The fields that say which row of which review a work-list entry is about.

    >>> row_name("f001", {"family": "PTHR00001", "node": "PANTHER:PTN000000001", "term": "GO:0005739", "note": "n"})
    {'batch': 'f001', 'family': 'PTHR00001', 'node': 'PANTHER:PTN000000001', 'term': 'GO:0005739'}
    >>> row_name("g001", {"gene": "human/A", "term": "GO:0005739", "negated": True})
    {'batch': 'g001', 'gene': 'human/A', 'term': 'GO:0005739', 'negated': True}
    """
    entry: dict[str, Any] = {"batch": batch}
    for field in ("gene", "family", "node", "term"):
        if row.get(field):
            entry[field] = row[field]
    if row.get("negated"):
        entry["negated"] = True
    return entry


def worklist(runs: Path = RUNS) -> dict[str, Any]:
    """What the re-read leaves for a curator, from the run records in ``runs``.

    Every row left for adjudication or not read, and every applied row on which the reader
    left a note: an applied row quotes its tree file and so drops out of the work list and
    out of the validator's warnings, which would otherwise make the note the last anyone
    hears of it. Also every review that quotes its tree file in an applied row and does not
    list the file under ``references``, with the reason the entry could not be added, and
    every applied row whose sentence a merge kept under a text main had changed: there
    main's text and the re-read's sentence stand in one reason, and a count would not say
    in which rows. A kept row with a reader's note is in both lists, and
    ``kept_with_note`` counts those rows.
    """
    groups: dict[str, list[dict[str, Any]]] = {"adjudicate": [], "not_read": [], "applied_with_note": []}
    kept_rows: list[dict[str, Any]] = []
    standing = disputed = moved = kept_noted = 0
    main_text: Counter[str] = Counter()
    unlisted: dict[str, str] = {}
    for path in sorted(runs.glob("*.yaml")):
        record = load(path)
        left = {id(row) for row in standing_contradictions(record["rows"])}
        faulted = {id(row) for row in disputed_contradictions(record["rows"])}
        standing += len(left)
        disputed += len(faulted)
        quoting = {unit_of(row) for row in record["rows"] if row.get("outcome") == "applied"}
        unlisted.update({unit: str(why) for unit, why in mapping(record.get(NOT_LISTED)).items() if unit in quoting})
        for row in record["rows"]:
            outcome = row.get("outcome", "")
            if kept_over_main_change(row):
                found = main_text_finding(row) or "unread"
                main_text[found] += 1
                named = {**row_name(record["batch"], row), **{field: row[field] for field in KEPT_FIELDS if row.get(field)}}
                if found != "agrees":
                    named[f"main_text_{found}"] = True
                kept_rows.append(named)
                kept_noted += bool(row.get("note"))
            group = outcome if outcome in ("adjudicate", "not_read") else "applied_with_note" if row.get("note") else ""
            if not group:
                continue
            entry = row_name(record["batch"], row)
            if id(row) in left:
                entry["contradicted_and_left"] = True
            if id(row) in faulted:
                entry["contradiction_disputed"] = True
            if needs_new_reading(row):
                entry["needs_new_reading"] = True
                moved += 1
                finding = main_text_finding(row) or "unread"
                main_text[finding] += 1
                if finding != "agrees":
                    entry[f"main_text_{finding}"] = True
            for field in WORKLIST_FIELDS:
                if row.get(field) not in (None, "", []):
                    entry[field] = row[field]
            problem = mapping(row.get("verifier")).get("problem")
            if problem and outcome == "adjudicate":
                entry["verifier_problem"] = problem
            groups[group].append(entry)
    return {
        "generated_by": "projects/IBA_REVIEW/tree-rereview/tree_rereview.py worklist",
        "about": (
            "Rows of the tree re-read that need a curator. adjudicate: the reading calls for a judgement, "
            "the verifier disagreed, or the edit could not be placed; nothing was changed. not_read: no "
            "reading was returned. applied_with_note: the row was edited (a quote and a sentence, or a "
            "corrected reason), and the reader noted something the edit does not settle, often a verdict "
            "or failure mode that no longer fits. A note was written from the row as it stood before the "
            "edit, so it can describe something the edit has since changed, such as a row without any "
            "supported_by. contradicted_and_left marks an adjudicate row whose reading of a contradiction "
            "the verifier accepted whole, drafted correction included, and on which nothing was edited; such "
            "a row is corrected by hand before its batch is pushed, so the count is normally 0. "
            "contradiction_disputed marks an adjudicate row on which a contradiction was read and the "
            "verifier faulted the reading or its drafted correction, or never saw the row. In many of these "
            "the verifier accepted the finding itself (verifier_problem says which), so the review may still "
            "state something the tree contradicts; no agreed correction exists, and the row needs a new "
            "reading. needs_new_reading marks an adjudicate row whose review changed on main after it was "
            "read: either its edit was not carried over at a merge, or it was already waiting for a curator "
            "when main rewrote it (changed_on_main says what changed). Its action, tree_reading and note "
            "describe the review as it was read and may no longer describe the committed one. Such a row is "
            "in neither of the two contradiction counts. Before such a row is given up, main's present text is "
            "read against the row's tree file, and main_text_read says when and what was found: agrees "
            "(nothing the text states that bears on its present verdict is contradicted by the tree file, and "
            "it leaves out no fact that stands against that verdict), silent (it leaves out such a fact that "
            "the given-up sentence carried; counted as main_text_silent) or contradicted (it states something "
            "the tree file contradicts, and the verdict or what it asks for rests on that; counted as "
            "main_text_contradicted and normally 0, because such a row is corrected by hand before the merge "
            "is pushed and is then applied again). A slip that does not bear on the verdict, such as a leaf "
            "count that is off by one, is noted in the entry and does not change the finding. "
            "kept_over_main_change counts applied rows whose review row "
            "main changed after the reading and whose sentence and quotes a merge kept under main's new text; "
            "each records changed_on_main and main_text_read in the same way, and the list of that name "
            "names every one of them. A kept row on which the reader also left a note is under "
            "applied_with_note as well, with the same two fields, so those rows are in the file twice; "
            "kept_with_note counts them. main_text_unread counts rows "
            "given up, or kept, without that reading and is 0 when a merge is pushed. tree_file_not_listed "
            "names each review that quotes "
            "its tree file in an applied row and does not list the file under references, with the reason "
            "the script could not add the entry; a curator adds a references list to such a review."
        ),
        "counts": {
            **{group: len(rows) for group, rows in groups.items()},
            "contradicted_and_left": standing,
            "contradiction_disputed": disputed,
            "needs_new_reading": moved,
            "kept_over_main_change": len(kept_rows),
            "kept_with_note": kept_noted,
            "main_text_unread": main_text["unread"],
            "main_text_silent": main_text["silent"],
            "main_text_contradicted": main_text["contradicted"],
            "tree_file_not_listed": len(unlisted),
        },
        "tree_file_not_listed": dict(sorted(unlisted.items())),
        "kept_over_main_change": kept_rows,
        **groups,
    }


def requote(pr: str = "", jobs: int = 4) -> list[str]:
    """Add to applied rows any sentence their quotes should include and do not (:func:`required_sentences`).

    The first batches were applied before that rule. The sentence is added as one more
    ``supported_by`` entry; nothing else changes. Returns one line per changed review.
    """
    changed: dict[str, list[tuple[dict[str, Any], list[tuple[int, str]]]]] = {}
    originals: dict[str, str] = {}
    records: dict[Path, dict[str, Any]] = {}
    for path in sorted(RUNS.glob("*.yaml")):
        record = records[path] = load(path)
        for row in record["rows"]:
            if row.get("outcome") != "applied":
                continue
            unit = unit_of(row)
            review_path = review_path_of(unit)
            text = review_path.read_text(encoding="utf-8")
            reached = matching_rows(yaml.load(text, Loader=Loader) or {}, row)
            source = quote_source(row)
            if len(reached) != 1 or source is None:
                continue
            summary, _, reference = source
            quoted = " ".join(
                str(item.get("supporting_text", ""))
                for item in reached[0].get("supported_by") or []
                if isinstance(item, dict) and item.get("reference_id") == reference
            )
            parts = sentences(summary)
            missing = [(number, what) for number, what in required_sentences(row, summary, reached[0]) if parts[number - 1] not in quoted]
            if not missing:
                continue
            numbers = sorted({number for number, _ in missing})
            edit = RowEdit(
                row["term"], negated=row["negated"], node_id=row.get("node", ""),
                add_support=tuple((reference, parts[number - 1]) for number in numbers),
            )
            originals.setdefault(unit, text)
            review_path.write_text(apply_row_edits(text, [edit]), encoding="utf-8")
            row["quotes_added"] = numbers
            changed.setdefault(unit, []).append((row, missing))
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        results = dict(zip(changed, pool.map(lambda unit: validate(review_path_of(unit)), changed)))
    scaffolder = _new_history()
    written: list[Path] = []
    lines: list[str] = []
    failed = failed_units(results)
    for unit, rows in changed.items():
        if unit in failed:
            review_path_of(unit).write_text(originals[unit], encoding="utf-8")
            forget_added_quotes([row for row, _ in rows])
            lines.append(f"{unit}: put back, the review no longer validated with the added quotes: {failed[unit]}")
            continue
        gene = "/" in unit
        details = [
            "The first pass of the tree re-read quoted the tree file on these rows without the sentence that "
            "stands against the verdict. That sentence is now quoted as well, as one more supported_by entry. "
            "Reasons and verdicts are unchanged.",
            "",
            *(
                f"- {row['node'] + ' ' if row.get('node') else ''}{row['term']} ({row['action']}): "
                + "; ".join(f"sentence {number}, {what}" for number, what in missing)
                for row, missing in rows
            ),
        ]
        target = (
            ["--kind", "gene", "--organism", unit.split("/")[0], "--slug", unit.split("/")[1], "--sections", "existing_annotations"]
            if gene else
            ["--kind", "other", "--slug", unit, "--path", f"interpro/panther/{unit}/{unit}-review.yaml", "--sections", "node_assessments"]
        )
        written.append(write_history(scaffolder, [
            *target, "--event", "EDIT", "--outcome", "changed", "--agent-tool", "claude-code", *(["--pr", pr] if pr else []),
            "--summary", "Quote the tree sentences that stand against the verdict", "--details", "\n".join(details),
        ]))
        lines.append(f"{unit}: {len(rows)} row(s)")
    for path, record in records.items():
        path.write_text(dump(record), encoding="utf-8")
    valid, output = validate_history(written)
    if not valid:
        raise SystemExit(f"history records do not validate:\n{output}")
    return lines


def collect(journal: Path) -> dict[str, dict[str, Any]]:
    """The results of a reading workflow, by batch: ``{"g001": {"analysis": ..., "verification": ...}}``.

    The workflow journal has a ``started`` line per agent, labelled ``read:<batch>`` or
    ``verify:<batch>``, and a ``result`` line with what the agent returned.
    """
    labels: dict[str, str] = {}
    results: dict[str, dict[str, Any]] = {}
    for line in journal.read_text(encoding="utf-8").splitlines():
        rec = json.loads(line)
        if rec.get("type") == "started":
            labels[rec["agentId"]] = rec.get("label", "")
        elif rec.get("type") == "result" and isinstance(rec.get("result"), dict):
            stage, _, batch = labels.get(rec.get("agentId"), "").partition(":")
            if stage in ("read", "verify") and batch:
                results.setdefault(batch, {})["analysis" if stage == "read" else "verification"] = rec["result"]
    return results


def batch_notes(record: dict[str, Any]) -> list[str]:
    """What the operator should see about an applied batch beyond its outcome counts, one line each.

    A review whose tree file could not be listed under ``references``; every row that both
    agents found contradicted and that was left, which is corrected by hand before the
    batch is pushed; and how many rows have a contradiction read but no agreed correction,
    which need a new reading.
    """
    lines = [
        f"  {unit}: tree file not listed under references: {why}"
        for unit, why in sorted(mapping(record.get(NOT_LISTED)).items())
    ]
    for row in standing_contradictions(record["rows"]):
        lines.append(
            f"  {unit_of(row)} {row.get('node', '')} {row['term']}: the review states something the tree "
            f"contradicts and was left as it is ({row.get('outcome_detail', '')}); correct it by hand before "
            "the batch is pushed"
        )
    disputed = len(disputed_contradictions(record["rows"]))
    if disputed:
        lines.append(
            f"  {disputed} row{'s' if disputed != 1 else ''} where a contradiction was read and the verifier faulted "
            "the reading or its draft, or never saw the row: no agreed correction, a new reading is needed "
            "(contradiction_disputed in needs-curator.yaml)"
        )
    return lines


def finish(journal: Path, date: str, jobs: int = 4, pr: str = "") -> list[str]:
    """Record and apply every batch of a finished workflow run; returns one line per batch."""
    RUNS.mkdir(exist_ok=True)
    lines = []
    for batch, results in sorted(collect(journal).items()):
        if run_path(batch).exists():
            lines.append(f"{batch}: already recorded, left alone")
            continue
        if "analysis" not in results or "verification" not in results:
            lines.append(f"{batch}: {'no reading' if 'analysis' not in results else 'no verification'} returned; nothing recorded")
            continue
        record = make_record(batch, results["analysis"], results["verification"], date)
        run_path(batch).write_text(dump(record), encoding="utf-8")
        readings = Counter(row.get("tree_reading", "(not read)") for row in record["rows"])
        checked = [row["verifier"]["agrees"] for row in record["rows"] if "verifier" in row]
        outcomes = apply_batch(batch, jobs, pr)
        lines.append(
            f"{batch}: {len(record['rows'])} rows; readings {dict(readings)}; verifier checked {len(checked)}, "
            f"disagreed on {checked.count(False)}; outcomes {dict(outcomes)}"
        )
        lines += batch_notes(load(run_path(batch)))
    WORKLIST.write_text(dump(worklist()), encoding="utf-8")
    return lines


def status() -> str:
    """Progress over the committed plan and run records."""
    lines = []
    for path, units in ((PLAN, "genes"), (FAMILY_PLAN, "families")):
        if not path.exists():
            continue
        plan = load(path)
        outcomes: Counter[str] = Counter()
        readings: Counter[str] = Counter()
        done = 0
        for entry in plan["batches"]:
            run = run_path(entry["id"])
            if not run.exists():
                continue
            done += 1
            for row in load(run)["rows"]:
                outcomes[row.get("outcome", "?")] += 1
                readings[row.get("tree_reading", "(not read)")] += 1
        lines += [
            f"{path.name}: {plan['rows']} rows in {plan[units]} {units}, {len(plan['batches'])} batches; {done} recorded",
            "  outcomes: " + ", ".join(f"{name} {count}" for name, count in outcomes.most_common()),
            "  readings: " + ", ".join(f"{name} {count}" for name, count in readings.most_common()),
        ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("plan").add_argument("--families", action="store_true")
    dossier = commands.add_parser("dossier")
    dossier.add_argument("batch")
    dossier.add_argument("--out", type=Path, required=True)
    inputs = commands.add_parser("inputs")
    inputs.add_argument("batches", nargs="+")
    inputs.add_argument("--out", type=Path, required=True)
    record = commands.add_parser("record")
    record.add_argument("batch")
    record.add_argument("--analysis", type=Path, required=True)
    record.add_argument("--verification", type=Path)
    record.add_argument("--date", required=True)
    apply = commands.add_parser("apply")
    apply.add_argument("batch")
    apply.add_argument("--jobs", type=int, default=4)
    apply.add_argument("--pr", default="", help="pull request number or URL for the history records")
    done = commands.add_parser("finish")
    done.add_argument("--journal", type=Path, required=True)
    done.add_argument("--date", required=True)
    done.add_argument("--jobs", type=int, default=4)
    done.add_argument("--pr", default="", help="pull request number or URL for the history records")
    commands.add_parser("status")
    commands.add_parser("worklist")
    commands.add_parser("check")
    drift = commands.add_parser("changed-on-main")
    drift.add_argument("base", help="the merge base")
    drift.add_argument("main", help="main's tip")
    vouched = commands.add_parser("vouch")
    vouched.add_argument("batch")
    vouched.add_argument("unit", help="org/GENE or PTHR family")
    vouched.add_argument("term")
    vouched.add_argument("--node", default="", help="PANTHER:PTN... for a family row")
    vouched.add_argument("--date", required=True)
    vouched.add_argument("--changed", required=True, help="what main changed in the row")
    vouched.add_argument("--read", required=True, help="agrees: ..., silent: ... or contradicted: ...")
    for name in ("requote", "references"):
        again = commands.add_parser(name)
        again.add_argument("--jobs", type=int, default=4)
        again.add_argument("--pr", default="", help="pull request number or URL for the history records")
    args = parser.parse_args(argv)

    if args.command == "plan":
        path = FAMILY_PLAN if args.families else PLAN
        if path.exists():
            raise SystemExit(f"{path.relative_to(ROOT)} exists; a plan is made once and then kept")
        plan = build_family_plan() if args.families else build_plan()
        path.write_text(dump(plan), encoding="utf-8")
        print(f"{plan['rows']} rows, {len(plan['batches'])} batches")
    elif args.command == "dossier":
        print(write_dossier(args.batch, args.out))
    elif args.command == "inputs":
        print(json.dumps(workflow_inputs(args.batches, args.out)))
    elif args.command == "record":
        RUNS.mkdir(exist_ok=True)
        verification = json.loads(args.verification.read_text(encoding="utf-8")) if args.verification else None
        made = make_record(args.batch, json.loads(args.analysis.read_text(encoding="utf-8")), verification, args.date)
        run_path(args.batch).write_text(dump(made), encoding="utf-8")
        print(Counter(row.get("tree_reading", row["outcome"]) for row in made["rows"]))
    elif args.command == "apply":
        print(dict(apply_batch(args.batch, args.jobs, args.pr)))
    elif args.command == "finish":
        print("\n".join(finish(args.journal, args.date, args.jobs, args.pr)))
    elif args.command == "worklist":
        made = worklist()
        WORKLIST.write_text(dump(made), encoding="utf-8")
        print(f"{WORKLIST.relative_to(ROOT)}: {made['counts']}")
    elif args.command == "check":
        problems = applied_problems()
        for label, found in problems.items():
            print(f"{label}: {'; '.join(found)}")
        print(f"{len(problems)} applied rows with a problem")
        return 1 if problems else 0
    elif args.command == "changed-on-main":
        changes = changed_between(args.base, args.main)
        for change in changes:
            read = f"; main's text last read {change['main_text_read']}" if change["main_text_read"] else ""
            label = " ".join(part for part in (change["batch"], change["unit"], change["node"], change["term"]) if part)
            print(f"{label} [{change['outcome']}]: {', '.join(change['fields'])}{read}")
        print(f"{len(changes)} rows of the run records changed between {args.base[:10]} and {args.main[:10]}")
    elif args.command == "vouch":
        print(vouch(args.batch, args.unit, args.term, args.node, args.date, args.changed, args.read))
    elif args.command == "requote":
        print("\n".join(requote(args.pr, args.jobs)) or "every applied row already quotes what it has to")
    elif args.command == "references":
        listed, skipped = list_tree_references(args.pr, args.jobs)
        print(f"{len(listed)} reviews now list their tree file under references; {len(skipped)} left as they were")
        for unit, why in sorted(skipped.items()):
            print(f"  {unit}: {why}")
    else:
        print(status())
    return 0


if __name__ == "__main__":
    sys.exit(main())
