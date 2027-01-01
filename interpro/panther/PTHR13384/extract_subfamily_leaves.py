"""Print the PTHR13384 leaf assignments from the local PANTHER 19.0 release."""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    tree = PantherRelease().tree("PTHR13384")
    if tree is None:
        raise SystemExit("PTHR13384 is missing from the local PANTHER release.")

    leaves = sorted(
        (tree.subfamily_of[an], node.long_id, tree.ptn_of[an])
        for an, node in tree.nodes.items()
        if node.event == "LEAF"
    )
    print("# PANTHER 19.0 tree leaf identifiers and PAINT node-table subfamily assignments.")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["subfamily", "node", "leaf_long_id"])
    for subfamily, long_id, node_id in leaves:
        writer.writerow([subfamily, node_id, long_id])


if __name__ == "__main__":
    main()
