"""Trace the B8441 ERG9 TreeGrafter reference through the PANTHER 19.0 release."""

import argparse
import csv
from pathlib import Path

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="PANTHER 19.0 SQLite file")
    args = parser.parse_args()
    release = PantherRelease(args.db)
    if release.manifest()["release"] != "19.0":
        parser.error("This review uses PANTHER release 19.0.")

    gene_dir = Path(__file__).resolve().parents[1]
    with (gene_dir / "ERG9-goa.tsv").open() as handle:
        grafts = {
            row["WITH/FROM"]
            for row in csv.DictReader(handle, delimiter="\t")
            if row["REFERENCE"] == "GO_REF:0000118"
        }
    if len(grafts) != 1:
        parser.error(f"Expected one TreeGrafter reference in ERG9 GOA, found {sorted(grafts)}.")
    graft = grafts.pop()
    placement = release.locate_node(graft)
    if placement is None:
        parser.error(f"{graft} is missing from the release.")
    family, node = placement
    tree = release.tree(family)
    if tree is None or not tree.is_leaf(node):
        parser.error(f"{family} {node} is not a reference leaf.")
    leaf = tree.leaf(node)
    path = [tree.ptn_of[ancestor] for ancestor in tree.lineage(node)]
    print(f"{graft} = {family} {node}, {tree.subfamily_of[node]}, {leaf.organism} {leaf.accession}")
    print(" -> ".join(path))

    paint = gene_dir.parents[2] / "interpro" / "panther" / family / f"{family}-paint.tsv"
    with paint.open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if row["node"] in path:
                print(row["node"], row["go_id"], row["evidence"], f"negated={row['negated']}")


if __name__ == "__main__":
    main()
