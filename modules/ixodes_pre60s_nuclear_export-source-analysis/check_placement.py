"""Trace the QuickGO PANTHER placements to the human comparators in release 19.0.

Run from the repository root after `just fetch-panther-release`:
    uv run python modules/ixodes_pre60s_nuclear_export-source-analysis/check_placement.py
"""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    output = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    output.writerow(["accession", "graft_node", "graft_node_member", "human", "common_ancestor",
                     "event", "large_subunit_export_gain", "graft_below_gain"])
    # The third tick entry tests the other branch of the exportin-1/5 family.
    for accession, family, graft, human, gain in [
        ("A0ACM8DL15", "PTHR12746", "PTN000978452", "Q96D46", "PTN000297338"),
        ("A0ACM8DMV5", "PTHR11223", "PTN000880902", "O14980", "PTN000131787"),
        ("A0ACM8F274", "PTHR11223", "PTN000131753", "O14980", "PTN000131787"),
    ]:
        tree = release.tree(family)
        if tree is None:
            raise SystemExit(f"Missing {family} in PANTHER release")
        human_leaf = tree.find_leaf(f"UniProtKB:{human}")
        if human_leaf is None:
            raise SystemExit(f"Missing comparator {human} in {family}")
        node = tree.an_of[graft]
        ancestor = tree.mrca(node, human_leaf)
        output.writerow([accession, graft, tree.nodes[node].long_id or "internal", human,
                         tree.ptn_of[ancestor], tree.nodes[ancestor].event, gain,
                         tree.is_ancestor(tree.an_of[gain], node)])


if __name__ == "__main__":
    main()
