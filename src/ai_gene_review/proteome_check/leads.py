"""Turn the weak steps of a proteome check into a list of genes to curate.

A module step and the organism's annotation can disagree in two ways, and each is a
reason to open a gene:

``FUNCTION_NOT_ANNOTATED``
    a protein matches the step by sequence, but GOA does not give it the step's function.
    Either the annotation is missing or the protein is a paralog that lost the function.
``FUNCTION_OUTSIDE_FAMILY``
    GOA gives the function only to proteins that the step's own family, domain and
    ortholog selectors do not reach. Either the module misses a real carrier or the
    annotation is wrong. ``annotation_evidence`` tells the two apart: an experimental
    row points at the module, an inferred one at the annotation.

A lead is a question, not an annotation. A module is this project's own claim, so it is
never evidence for a gene; the review still needs a publication or a record.

Only steps that keep a module from full support are listed. A bacterial variant that the
organism does not need, because another variant of the same step holds, gives no lead.

Only catalytic and transporter functions are listed. "Structural molecule activity" or an
adaptor term says too little for its absence to be worth a curator's time.
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any, Iterable, Optional

from ai_gene_review.module_logic import Atom, gap_report
from ai_gene_review.proteome_check.evaluate import Run, Support
from ai_gene_review.proteome_check.index import Proteome

KINDS = ("FUNCTION_OUTSIDE_FAMILY", "FUNCTION_NOT_ANNOTATED")
_ID = re.compile(r"^id:\s*['\"]?([A-Z0-9]+)", re.MULTILINE)


def review_folders(genes: Path) -> dict[str, str]:
    """UniProt accession -> gene folder name, for every review of one organism."""
    found = {}
    for path in sorted(genes.glob("*/*-ai-review.yaml")):
        with path.open() as fh:
            if match := _ID.search(fh.read(2000)):
                found[match.group(1)] = path.parent.name
    return found


def classify(atom: Atom, s: Support, p: Proteome) -> Optional[tuple[str, frozenset[str]]]:
    """The kind of lead one step gives and the proteins it concerns, or ``None``."""
    if not any(p.go.primary(f) in p.carrier_terms for f in atom.function_ids):
        return None
    if s.tier == "UNCONFIRMED":
        return "FUNCTION_NOT_ANNOTATED", s.sequence
    if s.tier == "FUNCTION_ONLY" and s.selectable:
        return "FUNCTION_OUTSIDE_FAMILY", s.function
    return None


def nearest_annotation(accessions: Iterable[str], functions: Iterable[str], p: Proteome) -> list[str]:
    """The most specific ancestors of ``functions`` that GOA does give these proteins."""
    accessions = set(accessions)
    held = {t for f in functions for t in p.go.ancestors(f)
            if t in p.carrier_terms and accessions & p.functions.get(t, set())}
    general = {a for t in held for a in p.go.ancestors(t) if a != t}
    return [f"{t} {p.go.names[t]}" for t in sorted(held - general)]


def reached_by(accessions: set[str], s: Support) -> list[str]:
    """Which sequence tests found these proteins."""
    return [name for name in ("named", "family", "ortholog", "subfamily") if accessions & getattr(s, name)]


def collect(run: Run, genes: Path) -> list[dict[str, Any]]:
    """One row per function and set of genes, easiest to resolve first.

    Modules of the ``OUTGROUP`` group are left out: the organism is not expected to run them.
    """
    p = run.proteome
    folders = review_folders(genes)
    skip = {m["module"] for m in run.result["modules"] if m["group"] == "OUTGROUP"}
    rows: dict[tuple[str, tuple[str, ...], frozenset[str]], dict[str, Any]] = {}
    for stem, supports in run.supports.items():
        if stem in skip:
            continue
        gaps = gap_report(run.circuits[stem], lambda a: supports[a].tier == "CONCORDANT")
        for atom in dict.fromkeys(a for gap in gaps for a in gap.absent):
            s = supports[atom]
            if (found := classify(atom, s, p)) is None:
                continue
            kind, accessions = found
            functions = tuple(sorted({p.go.primary(f) for f in atom.function_ids}))
            key = (kind, functions, frozenset(p.locus[a] for a in accessions))
            step = atom.node_id.split("#")[-1]
            if key in rows:
                rows[key]["steps"].setdefault(step, set()).add(stem)
                continue
            by_gene: dict[str, set[str]] = {}
            for a in accessions:
                by_gene.setdefault(p.locus[a], set()).add(a)
            listed = []
            for _, accs in sorted(by_gene.items()):
                preferred = sorted(accs, key=lambda a: (a not in p.reviewed, a))
                entry: dict[str, Any] = {"gene": p.label(preferred[0]), "accession": preferred[0],
                                         "swiss_prot": preferred[0] in p.reviewed}
                if folder := next((folders[a] for a in preferred if a in folders), None):
                    entry["review"] = folder
                if kind == "FUNCTION_NOT_ANNOTATED":
                    entry["reached_by"] = reached_by(accs, s)
                    if near := nearest_annotation(accs, functions, p):
                        entry["nearest_annotation"] = near
                listed.append(entry)
            row: dict[str, Any] = {
                "kind": kind, "function": [f"{f} {p.go.names.get(f, 'OBSOLETE_OR_UNKNOWN')}" for f in functions]}
            if kind == "FUNCTION_OUTSIDE_FAMILY":
                row["annotation_evidence"] = "EXPERIMENTAL" if s.function_exp & s.function else "INFERRED"
            rows[key] = {**row, "gene_count": len(listed), "genes": listed, "steps": {step: {stem}}}
    ordered = sorted(rows.values(), key=lambda r: (
        KINDS.index(r["kind"]), r.get("annotation_evidence") == "EXPERIMENTAL", r["gene_count"],
        all("review" in g for g in r["genes"]), r["function"]))
    for r in ordered:
        r["steps"] = [{"step": step, "modules": sorted(stems)} for step, stems in sorted(r["steps"].items())]
    return ordered


def document(run: Run, genes: Path) -> dict[str, Any]:
    """The lead list with its counts."""
    rows = collect(run, genes)
    return {
        "organism": run.result["proteome"]["code"],
        "summary": {
            "leads": dict(Counter(r["kind"] for r in rows)),
            "single_gene_leads": sum(r["gene_count"] == 1 for r in rows),
            "single_gene_leads_without_review": sum(
                r["gene_count"] == 1 and "review" not in r["genes"][0] for r in rows),
        },
        "leads": rows,
    }
