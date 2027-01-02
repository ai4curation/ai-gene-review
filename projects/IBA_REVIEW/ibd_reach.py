"""How far each IBD reaches beyond the evidence that placed it.

Every gain IBD in ``interpro/panther/*/*-tree-nodes.yaml`` records how many leaves sit
below the annotated node and how many steps separate that node from the most recent
common ancestor of its seeds. The product of the two is a reach measure: a term asserted
many steps above a single seed is inherited by clades that contributed no evidence.

Reach is a **pointer, not a verdict**. A deep placement is exactly what a PAINT curator
should make when a function is genuinely ancestral, so a single seed at LUCA for a
catalytic activity is usually right (see "What the count is for" in ../IBA_REVIEW.md).
The aspect is what makes reach worth reading: a compartment does not inherit the way
catalysis does, so a single-seed cellular-component IBD placed far above its seed is the
subset worth opening.

Usage::

    python projects/IBA_REVIEW/ibd_reach.py                      # summary tables
    python projects/IBA_REVIEW/ibd_reach.py --aspect C           # one aspect
    python projects/IBA_REVIEW/ibd_reach.py --candidates         # write the YAML list
    python projects/IBA_REVIEW/ibd_reach.py --tsv reports/x.tsv  # every row, for joins
"""

from __future__ import annotations

import argparse
import collections
import glob
import statistics
from pathlib import Path
from typing import Any, Dict, Iterator, List

import yaml

PROJECT_ROOT = Path(__file__).resolve().parents[2]
TREE_NODES_GLOB = "interpro/panther/*/*-tree-nodes.yaml"
CANDIDATES_PATH = Path(__file__).resolve().parent / "ibd-reach-candidates.yaml"

#: A term is flagged when it sits at least this many steps above its seeds' MRCA and the
#: node covers at least this many leaves. Both are deliberately loose: the point is to
#: bound a reading list, not to assert that everything inside it is wrong.
MIN_STEPS = 10
MIN_LEAVES = 100

#: Cellular component. A compartment claim does not inherit the way an ancestral
#: catalytic activity does, so this is the aspect where reach is most diagnostic.
SUSPICIOUS_ASPECT = "C"


def iter_assertions(root: Path = PROJECT_ROOT) -> Iterator[Dict[str, Any]]:
    """Yield one record per gain IBD assertion that has a resolved seed MRCA.

    Losses (IRD/IKR) and assertions whose seeds do not resolve to leaves of the cached
    tree are skipped: without a seed MRCA there is no distance to measure.
    """
    for path in sorted(root.glob(TREE_NODES_GLOB)):
        doc = yaml.safe_load(path.read_text())
        if not doc:
            continue
        family = doc.get("family") or path.parent.name
        for node in doc.get("nodes") or []:
            for a in node.get("assertions") or []:
                if a.get("negated") or a.get("evidence") != "IBD":
                    continue
                steps = a.get("seed_mrca_steps_below_node")
                resolved = a.get("seeds_resolved") or 0
                if steps is None or not resolved:
                    continue
                yield {
                    "family": family,
                    "node": node.get("node"),
                    "taxon": node.get("taxon") or "",
                    "event": node.get("event") or "",
                    "term": a.get("term"),
                    "aspect": a.get("aspect"),
                    "seeds_resolved": resolved,
                    "steps_below": steps,
                    "leaves": node.get("leaves") or 0,
                    "species": node.get("species") or 0,
                    "subfamilies": node.get("subfamilies") or 0,
                    "seed_branches": a.get("seed_branches"),
                    "node_branches": a.get("node_branches"),
                    "seed_mrca": a.get("seed_mrca") or "",
                    "paint_snapshot": a.get("date") or "",
                }


def flagged(rows: List[Dict[str, Any]], aspect: str | None = None) -> List[Dict[str, Any]]:
    """Single-seed assertions that reach far past their seed, widest first."""
    out = [
        r
        for r in rows
        if r["seeds_resolved"] == 1
        and r["steps_below"] >= MIN_STEPS
        and r["leaves"] >= MIN_LEAVES
        and (aspect is None or r["aspect"] == aspect)
    ]
    out.sort(key=lambda r: (-r["leaves"], -r["steps_below"]))
    return out


def _snapshot_year(row: Dict[str, Any]) -> str:
    return (row["paint_snapshot"] or "?")[:4]


def summarise(rows: List[Dict[str, Any]]) -> None:
    """Print the corpus counts, the per-aspect split and the snapshot-year gradient."""
    families = {r["family"] for r in rows}
    single = [r for r in rows if r["seeds_resolved"] == 1]
    print(
        f"{len(rows)} gain IBD assertions with a resolved seed MRCA, in {len(families)} families"
    )
    print(f"{len(single)} have exactly one resolved seed")
    print(
        f"{len(flagged(rows))} single-seed assertions sit >={MIN_STEPS} steps above their "
        f"seed and span >={MIN_LEAVES} leaves"
    )
    print(
        "\nsingle-seed by aspect: "
        + ", ".join(
            f"{k}={v}" for k, v in sorted(collections.Counter(r["aspect"] for r in single).items())
        )
    )
    if single:
        print(
            f"median reach, single-seed: {statistics.median(r['steps_below'] for r in single):.0f}"
            f" steps, {statistics.median(r['leaves'] for r in single):.0f} leaves"
        )

    cc_all = [r for r in rows if r["aspect"] == SUSPICIOUS_ASPECT]
    cc_single = [r for r in cc_all if r["seeds_resolved"] == 1]
    cc_flag = flagged(rows, SUSPICIOUS_ASPECT)
    if cc_single:
        print(
            f"median reach, single-seed CC: "
            f"{statistics.median(r['steps_below'] for r in cc_single):.0f} steps, "
            f"{statistics.median(r['leaves'] for r in cc_single):.0f} leaves"
        )
    print("\nOldest PAINT vintage against reach (cellular component):")
    for label, subset in (
        ("all CC gain IBDs", cc_all),
        ("single-seed CC", cc_single),
        ("single-seed CC, deep and wide", cc_flag),
    ):
        if not subset:
            continue
        n17 = sum(1 for r in subset if _snapshot_year(r) == "2017")
        print(f"  {label:<32} n={len(subset):<5} from 2017: {n17:<4} ({100 * n17 / len(subset):.1f}%)")

    if cc_flag:
        print(f"\nFlagged cellular-component assertions ({len(cc_flag)}), widest first:\n")
        head = (
            f"{'family':<12} {'node':<15} {'term':<12} {'steps':>5} {'leaves':>6} "
            f"{'spp':>4} {'snapshot':>9}  taxon"
        )
        print(head)
        print("-" * len(head))
        for r in cc_flag:
            print(
                f"{r['family']:<12} {r['node']:<15} {r['term']:<12} {r['steps_below']:>5} "
                f"{r['leaves']:>6} {r['species']:>4} {r['paint_snapshot']:>9}  {r['taxon']}"
            )


def write_candidates(rows: List[Dict[str, Any]], path: Path = CANDIDATES_PATH) -> None:
    """Write the flagged cellular-component list as YAML, for re-review."""
    cc_flag = flagged(rows, SUSPICIOUS_ASPECT)
    doc = {
        "generated_by": "projects/IBA_REVIEW/ibd_reach.py --candidates",
        "meaning": (
            "Gain IBDs on a cellular-component term with exactly one seed that resolves to a "
            f"leaf of the cached PANTHER tree, placed at least {MIN_STEPS} steps above that seed "
            f"on a node covering at least {MIN_LEAVES} leaves. Reach is a pointer, not a verdict: "
            "each row needs the node, the seed's own evidence and the recipient clades read "
            "before anything is asserted about it."
        ),
        "thresholds": {"min_steps_below_node": MIN_STEPS, "min_leaves": MIN_LEAVES},
        "rows": [
            {
                "family": r["family"],
                "node": r["node"],
                "term": r["term"],
                "node_taxon": r["taxon"],
                "steps_above_seed": r["steps_below"],
                "leaves_below_node": r["leaves"],
                "species_below_node": r["species"],
                "seed_leaf": r["seed_mrca"],
                "paint_snapshot": r["paint_snapshot"],
            }
            for r in cc_flag
        ],
    }
    path.write_text(yaml.safe_dump(doc, sort_keys=False, width=100))
    print(f"wrote {path.relative_to(PROJECT_ROOT)} ({len(cc_flag)} rows)")


def write_tsv(rows: List[Dict[str, Any]], path: Path) -> None:
    """Write every measured assertion, for joining against review verdicts."""
    import csv

    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(rows, key=lambda r: (-r["steps_below"], -r["leaves"]))
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(ordered)
    print(f"wrote {path} ({len(ordered)} rows)")


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--aspect", choices=["F", "P", "C"], help="restrict the flagged table")
    parser.add_argument(
        "--candidates", action="store_true", help="write ibd-reach-candidates.yaml"
    )
    parser.add_argument("--tsv", type=Path, help="write every measured row to this path")
    args = parser.parse_args(argv)

    rows = list(iter_assertions())
    if not rows:
        print(f"no tree-node extracts found under {TREE_NODES_GLOB}; run just phylo-family first")
        return 1

    if args.aspect:
        sel = flagged(rows, args.aspect)
        print(f"{len(sel)} flagged assertions for aspect {args.aspect}, widest first:")
        for r in sel:
            print(
                f"  {r['family']} {r['node']} {r['term']} "
                f"{r['steps_below']} steps, {r['leaves']} leaves, {r['species']} species"
            )
    else:
        summarise(rows)

    if args.candidates:
        write_candidates(rows)
    if args.tsv:
        write_tsv(rows, args.tsv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
