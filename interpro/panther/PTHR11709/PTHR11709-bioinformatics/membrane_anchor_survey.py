#!/usr/bin/env python3
"""Survey C-terminal membrane anchors across the PTHR11709 clade below a PAINT node.

PAINT asserts GO:0005886 (plasma membrane) at PTN000194708 (Bilateria) from a single
seed, human hephaestin (UniProtKB:Q9BQS7). This script tests whether a C-terminal
transmembrane anchor -- the structural feature that would put a multicopper oxidase
*in* the plasma membrane rather than outside it -- is shared by the whole clade below
that node, or is confined to particular subfamilies.

Method: for every leaf below the node, take the PANTHER 19.0 sequence and score
19-residue windows by Kyte-Doolittle mean hydrophobicity. A C-terminal anchor is
called when the most hydrophobic window of the whole protein lies in its last 12%
AND scores >= 1.6, the conventional threshold region for a membrane-spanning helix.
The same scan over the N-terminal 40 residues reports the signal peptide separately,
so a secreted protein is not mistaken for an anchored one.

This is a hydrophobicity scan, not a topology predictor: it does not model
orientation, and a GPI anchor (added after cleavage of a C-terminal signal) can
present as a weak C-terminal peak. Both limitations are stated in RESULTS.md.

Requires the release cache .cache/panther_release/PANTHER19.0.sqlite (gitignored;
see src/ai_gene_review/etl/panther_release.py) and the repo's own package.

Usage:
    python membrane_anchor_survey.py [--node PTN000194708] [--out member_anchors.tsv]
"""

from __future__ import annotations

import argparse
import csv
import sqlite3
import sys
from pathlib import Path

KD = dict(
    zip(
        "AVLIPFMWGSTCYNQDEKRH",
        [1.8, 4.2, 3.8, 4.5, -1.6, 2.8, 1.9, -0.9, -0.4, -0.8,
         -0.7, 2.5, -1.3, -3.5, -3.5, -3.5, -3.5, -3.9, -4.5, -3.2],
    )
)
WINDOW = 19
ANCHOR_MIN_KD = 1.6
CTERM_FRACTION = 0.12


def max_window(seq: str, window: int = WINDOW) -> tuple[float, int]:
    """Return (mean KD of the most hydrophobic window, 1-based start)."""
    if len(seq) < window:
        return (float("-inf"), 0)
    best = (float("-inf"), 0)
    for i in range(len(seq) - window + 1):
        h = sum(KD.get(c, 0.0) for c in seq[i : i + window]) / window
        if h > best[0]:
            best = (h, i + 1)
    return best


def classify(seq: str) -> dict:
    """Score one sequence for a C-terminal anchor and an N-terminal signal."""
    n = len(seq)
    peak_kd, peak_pos = max_window(seq)
    nterm_kd, _ = max_window(seq[:40])
    cterm_start = int(n * (1 - CTERM_FRACTION))
    peak_in_cterm = peak_pos >= cterm_start
    return {
        "length": n,
        "peak_kd": round(peak_kd, 2),
        "peak_pos": peak_pos,
        "peak_in_cterm": peak_in_cterm,
        "nterm_kd": round(nterm_kd, 2),
        "anchored": peak_in_cterm and peak_kd >= ANCHOR_MIN_KD,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--node", default="PTN000194708", help="PAINT node to survey below")
    ap.add_argument("--family", default="PTHR11709")
    ap.add_argument("--out", default="member_anchors.tsv")
    ap.add_argument(
        "--db",
        default=None,
        help="PANTHER release sqlite (default: <repo>/.cache/panther_release/PANTHER<rel>.sqlite)",
    )
    args = ap.parse_args()

    try:
        from ai_gene_review.etl.panther_release import PantherRelease
    except ImportError:
        print("ai_gene_review is not importable; run from the repo environment.", file=sys.stderr)
        return 2

    rel = PantherRelease(Path(args.db)) if args.db else PantherRelease()
    tree = rel.tree(args.family)
    if tree is None:
        print(f"no tree for {args.family}", file=sys.stderr)
        return 1
    located = rel.locate_node(args.node)
    if located is None:
        print(f"{args.node} is not a node of {args.family}", file=sys.stderr)
        return 1

    db = args.db or str(rel.db_path) if hasattr(rel, "db_path") else args.db
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    an_to_sf = {
        an: sf
        for (an, sf) in con.execute(
            "select an, subfamily from node where family=?", (args.family,)
        )
    }

    seqs = {}
    for key, seq in rel.sequences(args.family).items():
        for part in key.split("|"):
            if part.startswith("UniProtKB="):
                seqs[part.split("=", 1)[1]] = seq

    rows = []
    for an in tree.leaves_below(located[1]):
        leaf = tree.leaf(an)
        acc = leaf.accession
        seq = seqs.get(acc)
        if seq is None:
            rows.append(
                {
                    "accession": acc,
                    "organism": leaf.organism,
                    "subfamily": an_to_sf.get(an, ""),
                    "length": "",
                    "peak_kd": "",
                    "peak_pos": "",
                    "peak_in_cterm": "",
                    "nterm_kd": "",
                    "anchored": "no_sequence",
                }
            )
            continue
        r = classify(seq)
        rows.append(
            {
                "accession": acc,
                "organism": leaf.organism,
                "subfamily": an_to_sf.get(an, ""),
                **{k: ("true" if v is True else "false" if v is False else v) for k, v in r.items()},
            }
        )

    rows.sort(key=lambda r: (r["subfamily"], r["accession"]))
    out = Path(args.out)
    with out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

    scored = [r for r in rows if r["anchored"] in ("true", "false")]
    anchored = [r for r in scored if r["anchored"] == "true"]
    print(f"node {args.node}: {len(rows)} leaves, {len(scored)} with a sequence")
    print(f"  anchored: {len(anchored)}/{len(scored)}")
    by_sf: dict[str, list] = {}
    for r in scored:
        by_sf.setdefault(r["subfamily"], []).append(r["anchored"] == "true")
    for sf, vals in sorted(by_sf.items()):
        print(f"    {sf}: {sum(vals)}/{len(vals)} anchored")
    print(f"  wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
