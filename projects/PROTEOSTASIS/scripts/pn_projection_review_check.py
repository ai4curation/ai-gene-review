"""Compare the PN-to-GO projection with completed gene reviews.

A projected (gene, GO term, PN node) triple is a hypothesis. Once the gene has
a review, the review can support the term, reject it, or refine it. This script
lists the rejections, which usually mean a missing exclusion on the mapping
node, and the refinements, which sometimes mean the node has a sharper target.

    uv run python projects/PROTEOSTASIS/scripts/pn_projection_review_check.py
"""

from __future__ import annotations

import argparse
import csv
import re
from collections import Counter, defaultdict
from collections.abc import Iterable
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import yaml

DEFAULT_PROJECTION = Path(
    "projects/PROTEOSTASIS/reports/pn_projection/pn_projected_annotations.tsv"
)
DEFAULT_REVIEW_ROOT = Path("genes/human")

# Accessions of the O/P/Q series; unreviewed entries mostly use the others.
CLASSIC_ACCESSION = re.compile(r"[OPQ]\d[A-Z0-9]{3}\d$")

REJECTING = {"REMOVE", "MARK_AS_OVER_ANNOTATED"}
UNJUDGED = {"UNDECIDED", "PENDING"}


def verdict(rows: Iterable[dict[str, Any]]) -> str:
    """Summarise review rows that carry exactly the projected term.

    A NOT row contradicts the projection only if the review keeps it for the
    gene as a whole. One that names a single isoform or has a
    ``consistency_exception`` says nothing against the gene-level claim. One that
    nobody has judged yet leaves a kept term contested. A NOT row marked MODIFY
    counts as kept, even if its replacement is a different term, so check it by hand.

    >>> verdict([])
    'absent'
    >>> verdict([{"review": {"action": "ACCEPT"}}])
    'supported'
    >>> verdict([{"review": {"action": "REMOVE"}}])
    'rejected'
    >>> verdict([{"review": {"action": "MODIFY"}}, {"review": {"action": "REMOVE"}}])
    'refined'
    >>> verdict([{"negated": True, "review": {"action": "ACCEPT"}}])
    'rejected'
    >>> verdict([{"negated": True, "review": {"action": "MODIFY"}}])
    'rejected'
    >>> verdict([{"negated": True, "review": {"action": "REMOVE"}}])
    'absent'
    >>> verdict([{"review": {"action": "ACCEPT"}}, {"negated": True, "review": {"action": "ACCEPT"}}])
    'conflicting'
    >>> accepted = {"review": {"action": "ACCEPT"}}
    >>> verdict([accepted, {"negated": True, "isoform": "O43820-2", "review": {"action": "ACCEPT"}}])
    'supported'
    >>> excepted = {"action": "ACCEPT", "consistency_exception": {"reason": "assay context"}}
    >>> verdict([accepted, {"negated": True, "review": excepted}])
    'supported'
    >>> verdict([accepted, {"negated": True, "review": {"action": "UNDECIDED"}}])
    'contested'
    >>> verdict([accepted, {"negated": True}])
    'contested'
    >>> verdict([{"negated": True, "review": {"action": "UNDECIDED"}}])
    'undecided'
    >>> verdict([{"review": {"action": "UNDECIDED"}}])
    'undecided'
    """
    positive: set[str] = set()
    kept_not = open_not = False
    for row in rows:
        review = row.get("review") or {}
        action = review.get("action") or "PENDING"
        if row.get("negated"):
            if row.get("isoform") or review.get("consistency_exception"):
                continue
            open_not = open_not or action in UNJUDGED
            kept_not = kept_not or action not in REJECTING | UNJUDGED
        else:
            positive.add(action)
    keeps = bool(positive - REJECTING - UNJUDGED - {"MODIFY"})
    if kept_not:
        return "conflicting" if keeps else "rejected"
    if not positive:
        return "undecided" if open_not else "absent"
    if keeps:
        return "contested" if open_not else "supported"
    if "MODIFY" in positive:
        return "refined"
    return "undecided" if positive & UNJUDGED else "rejected"


def review_path(root: Path, gene: str) -> Path | None:
    """Return the review of the gene's canonical UniProt entry.

    A few plain folders (``DTD1``, ``UBE2F``) were created from an unreviewed
    entry, and the canonical accession has its own ``GENE__ACCESSION`` folder.
    That folder is used only then: for other genes the suffixed folder holds an
    alternative-ORF peptide or a paralog.
    """
    plain = root / gene / f"{gene}-ai-review.yaml"
    if plain.exists() and CLASSIC_ACCESSION.match(_entry_id(plain)):
        return plain
    for path in sorted(root.glob(f"{gene}__*/*-ai-review.yaml")):
        if CLASSIC_ACCESSION.match(path.parent.name.split("__")[1]):
            return path
    return plain if plain.exists() else None


def _entry_id(path: Path) -> str:
    match = re.search(r"(?m)^id:\s*(\S+)", path.read_text(encoding="utf-8"))
    return match.group(1) if match else ""


def _load(path: Path) -> dict[str, list[dict[str, Any]]]:
    review = yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader)
    rows: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in review.get("existing_annotations") or []:
        rows[row["term"]["id"]].append(row)
    return dict(rows)


def main() -> None:
    """Print the counts and every triple a review does not simply support."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--projection", type=Path, default=DEFAULT_PROJECTION)
    parser.add_argument("--review-root", type=Path, default=DEFAULT_REVIEW_ROOT)
    args = parser.parse_args()

    with args.projection.open(encoding="utf-8", newline="") as handle:
        triples = {
            (r["gene_symbol"], r["target_go_id"], r["mapping_subject_code"]): r["target_go_label"]
            for r in csv.DictReader(handle, delimiter="\t")
        }
    paths = {g: review_path(args.review_root, g) for g in sorted({t[0] for t in triples})}
    found = {gene: path for gene, path in paths.items() if path is not None}
    with ProcessPoolExecutor() as pool:
        reviews = dict(zip(found, pool.map(_load, found.values(), chunksize=20)))

    counts: Counter[str] = Counter()
    listed = []
    for (gene, go_id, node), label in sorted(triples.items()):
        outcome = verdict(reviews[gene].get(go_id, [])) if gene in reviews else "no review"
        counts[outcome] += 1
        if outcome in {"rejected", "refined", "conflicting", "contested", "undecided"}:
            listed.append((outcome, gene, f"{go_id} {label}", node))
    for outcome, count in counts.most_common():
        print(f"{outcome}\t{count}")
    for row in sorted(listed):
        print("\t".join(row))


if __name__ == "__main__":
    main()
