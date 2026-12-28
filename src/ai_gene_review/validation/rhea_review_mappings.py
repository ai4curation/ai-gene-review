"""Audit RHEA mappings on proposed GO terms against each other and the staged rhea2go set.

Gene reviews (and modules) request new GO terms in ``proposed_new_terms`` and say which Rhea
reaction each one corresponds to in ``proposed_mappings``. The RHEA project
stages its own view of the same reactions in ``projects/RHEA/rhea2go.sssom.yaml``.
The two use opposite directions: the SSSOM file has the reaction as subject
(``RHEA:x skos:broadMatch GO:y`` = "the GO term is broader than the reaction"),
while a review has the proposed term as subject (``term skos:narrowMatch RHEA:x``
= "the reaction is narrower than the term"). Getting the direction backwards is
the easiest mistake to make here and is invisible to schema validation, because
every predicate is individually valid.

The audit is corpus-wide, because each finding compares several files. What it
reports, by ``kind``:

* ``broad_match_to_reaction`` (ERROR): a proposed term ``skos:broadMatch`` a
  Rhea reaction, i.e. the term would be narrower than a single reaction. A GO
  activity term is never narrower than the reaction that defines it; this is
  almost always an inverted ``narrowMatch`` (the ECOLI/selO case).
* ``duplicate_exact_request`` (WARNING): one reaction is ``exactMatch``ed by
  proposals with different names, so GO would receive two requests for one
  term (the SGMS2 / SAMD8 ceramide phosphoethanolamine synthase case).
* ``proposal_for_mapped_reaction`` (WARNING): a proposal ``exactMatch``es a
  reaction that the staged set already maps ``exactMatch`` to an existing GO
  term, so either the proposal or the staged row is wrong.
* ``predicate_disagreement`` (INFO): a staged ``sssom:NoTermFound`` row and the
  review proposal that backs it disagree on exact versus close/related, so the
  staged row should be refreshed (RHEA:26522, where the review downgraded to
  ``closeMatch`` because the product's stereochemistry is disputed).
* ``unbacked_no_term_row`` (INFO): a staged ``sssom:NoTermFound`` row with no
  proposal mapping to its reaction, i.e. a term request nobody has written.

Run it with ``python -m ai_gene_review.validation.rhea_review_mappings`` (or
``just audit-rhea-review-mappings``). Exit status is 1 if any ERROR is found, so
it can gate CI; ``--strict`` also fails on WARNINGs.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Iterator

import yaml

try:  # The C loader is ~50x faster on the full corpus.
    _Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover - depends on the libyaml build
    _Loader = yaml.SafeLoader  # type: ignore[misc,assignment]

NO_TERM = "sssom:NoTermFound"
EXACT = "skos:exactMatch"
CLOSE_OR_RELATED = {"skos:closeMatch", "skos:relatedMatch"}
SEVERITY = {
    "broad_match_to_reaction": "ERROR",
    "duplicate_exact_request": "WARNING",
    "proposal_for_mapped_reaction": "WARNING",
    "predicate_disagreement": "INFO",
    "unbacked_no_term_row": "INFO",
}
DEFAULT_SSSOM = Path("projects/RHEA/rhea2go.sssom.yaml")


@dataclass(frozen=True)
class ReviewMapping:
    """One ``proposed_mappings`` entry whose target is a Rhea reaction."""

    path: str
    proposed_name: str
    predicate: str
    rhea_id: str


@dataclass(frozen=True)
class StagedRow:
    """One row of the staged SSSOM set (reaction as subject)."""

    rhea_id: str
    predicate: str
    object_id: str


@dataclass
class Finding:
    kind: str
    rhea_id: str
    detail: str
    paths: list[str] = field(default_factory=list)

    @property
    def severity(self) -> str:
        return SEVERITY[self.kind]


def _norm_name(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", name.lower()).strip()


def _proposals(node: object) -> Iterator[dict]:
    """Yield every ``proposed_new_terms`` entry anywhere in a document.

    Gene reviews keep the list at the top level; modules may also nest it.

    >>> doc = {"proposed_new_terms": [{"proposed_name": "a"}],
    ...        "parts": [{"proposed_new_terms": [{"proposed_name": "b"}]}]}
    >>> [p["proposed_name"] for p in _proposals(doc)]
    ['a', 'b']
    """
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "proposed_new_terms" and isinstance(value, list):
                yield from (p for p in value if isinstance(p, dict))
            else:
                yield from _proposals(value)
    elif isinstance(node, list):
        for item in node:
            yield from _proposals(item)


def review_mappings_from_doc(doc: dict, path: str) -> list[ReviewMapping]:
    """Extract the Rhea-targeted ``proposed_mappings`` of one gene review or module."""
    out: list[ReviewMapping] = []
    for proposal in _proposals(doc):
        name = str(proposal.get("proposed_name") or "")
        for mapping in proposal.get("proposed_mappings") or []:
            target = mapping.get("target_term") or {}
            rhea_id = str(target.get("id") or "")
            if rhea_id.startswith("RHEA:"):
                out.append(
                    ReviewMapping(
                        path, name, str(mapping.get("predicate") or ""), rhea_id
                    )
                )
    return out


def collect_review_mappings(paths: Iterable[Path]) -> list[ReviewMapping]:
    """Read every file that can hold a Rhea mapping; others are skipped unparsed."""
    out: list[ReviewMapping] = []
    for path in paths:
        text = path.read_text(encoding="utf-8")
        if "proposed_mappings:" not in text or "RHEA:" not in text:
            continue
        out.extend(review_mappings_from_doc(yaml.load(text, Loader=_Loader), str(path)))
    return out


def load_staged(sssom_path: Path) -> list[StagedRow]:
    """Read the staged SSSOM rows whose subject is a Rhea reaction, without duplicates."""
    doc = yaml.load(sssom_path.read_text(encoding="utf-8"), Loader=_Loader) or {}
    rows = []
    for m in doc.get("mappings") or []:
        subject = str(m.get("subject_id") or "")
        if subject.startswith("RHEA:"):
            rows.append(
                StagedRow(
                    subject,
                    str(m.get("predicate_id") or ""),
                    str(m.get("object_id") or ""),
                )
            )
    return list(dict.fromkeys(rows))


def audit(mappings: list[ReviewMapping], staged: list[StagedRow]) -> list[Finding]:
    findings: list[Finding] = []
    by_rhea: dict[str, list[ReviewMapping]] = defaultdict(list)
    for m in mappings:
        by_rhea[m.rhea_id].append(m)
        if m.predicate == "skos:broadMatch":
            findings.append(
                Finding(
                    "broad_match_to_reaction",
                    m.rhea_id,
                    f"'{m.proposed_name}' skos:broadMatch {m.rhea_id}: a GO activity term is "
                    "not narrower than one reaction; use skos:narrowMatch if the reaction is "
                    "one case of the term",
                    [m.path],
                )
            )

    for rhea_id, ms in sorted(by_rhea.items()):
        exact = [m for m in ms if m.predicate == EXACT]
        names = {_norm_name(m.proposed_name) for m in exact}
        if len(names) > 1:
            findings.append(
                Finding(
                    "duplicate_exact_request",
                    rhea_id,
                    "exactMatched by differently named proposals: "
                    + "; ".join(sorted({m.proposed_name for m in exact})),
                    sorted({m.path for m in exact}),
                )
            )

    staged_by_rhea: dict[str, list[StagedRow]] = defaultdict(list)
    for row in staged:
        staged_by_rhea[row.rhea_id].append(row)

    for rhea_id, rows in sorted(staged_by_rhea.items()):
        ms = by_rhea.get(rhea_id, [])
        mapped_exact = [
            r for r in rows if r.predicate == EXACT and r.object_id != NO_TERM
        ]
        no_term = [r for r in rows if r.object_id == NO_TERM]
        exact_props = [m for m in ms if m.predicate == EXACT]
        if mapped_exact and exact_props:
            findings.append(
                Finding(
                    "proposal_for_mapped_reaction",
                    rhea_id,
                    f"staged exactMatch to {', '.join(r.object_id for r in mapped_exact)}, "
                    "but proposed as a new term: "
                    + "; ".join(sorted({m.proposed_name for m in exact_props})),
                    sorted({m.path for m in exact_props}),
                )
            )
        for row in no_term:
            if not ms:
                findings.append(
                    Finding(
                        "unbacked_no_term_row",
                        rhea_id,
                        "no proposal maps to this reaction",
                    )
                )
                continue
            review_preds = {m.predicate for m in ms}
            staged_exact = row.predicate == EXACT
            if staged_exact and review_preds <= CLOSE_OR_RELATED:
                findings.append(
                    Finding(
                        "predicate_disagreement",
                        rhea_id,
                        f"staged {row.predicate} {NO_TERM}; review proposals use "
                        + ", ".join(sorted(review_preds)),
                        sorted({m.path for m in ms}),
                    )
                )
            elif row.predicate in CLOSE_OR_RELATED and EXACT in review_preds:
                findings.append(
                    Finding(
                        "predicate_disagreement",
                        rhea_id,
                        f"staged {row.predicate} {NO_TERM}; a review proposal uses {EXACT}",
                        sorted({m.path for m in ms if m.predicate == EXACT}),
                    )
                )
    order = {"ERROR": 0, "WARNING": 1, "INFO": 2}
    findings.sort(key=lambda f: (order[f.severity], f.kind, f.rhea_id))
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--genes-dir", type=Path, default=Path("genes"))
    parser.add_argument("--modules-dir", type=Path, default=Path("modules"))
    parser.add_argument("--sssom", type=Path, default=DEFAULT_SSSOM)
    parser.add_argument("--strict", action="store_true", help="also fail on WARNINGs")
    parser.add_argument("--quiet-info", action="store_true", help="omit INFO findings")
    args = parser.parse_args(argv)

    paths = sorted(args.genes_dir.glob("*/*/*-ai-review.yaml"))
    paths += sorted(args.modules_dir.glob("*.yaml"))
    mappings = collect_review_mappings(paths)
    findings = audit(mappings, load_staged(args.sssom))
    counts: dict[str, int] = defaultdict(int)
    for f in findings:
        counts[f.severity] += 1
        if args.quiet_info and f.severity == "INFO":
            continue
        where = f" [{', '.join(f.paths)}]" if f.paths else ""
        print(f"{f.severity}\t{f.kind}\t{f.rhea_id}\t{f.detail}{where}")
    print(
        f"{len(mappings)} RHEA mappings in reviews and modules; "
        + ", ".join(f"{counts[s]} {s}" for s in ("ERROR", "WARNING", "INFO")),
        file=sys.stderr,
    )
    if counts["ERROR"] or (args.strict and counts["WARNING"]):
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
