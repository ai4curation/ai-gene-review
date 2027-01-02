"""Report the yeast–human comparator branches and check for the tick accessions.

From the project root with the PANTHER 19.0 database used by just fetch-panther-release:
    uv run python modules/ixodes_nmd3_loading-source-analysis/reference_nodes.py
"""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["family", "tick", "tick_leaf", "yeast", "yeast_leaf", "human", "human_leaf",
                     "comparator_ancestor", "event", "taxon", "duplications_on_comparator_paths"])
    for family, tick, yeast, human in [
        ("PTHR11089", "A0ACM8DRJ2", "P53742", "Q13823"),
        ("PTHR12746", "A0ACM8DL15", "P38861", "Q96D46"),
    ]:
        tree = release.tree(family)
        if tree is None:
            raise SystemExit(f"Missing PANTHER tree {family}")
        tick_leaf, yeast_leaf, human_leaf = (
            tree.find_leaf(f"UniProtKB:{accession}") for accession in (tick, yeast, human)
        )
        if yeast_leaf is None or human_leaf is None:
            raise SystemExit(f"Missing a comparator in {family}: expected {yeast} and {human}")
        ancestor = tree.mrca(yeast_leaf, human_leaf)
        paths = set(tree.path(ancestor, yeast_leaf) + tree.path(ancestor, human_leaf))
        writer.writerow([family, tick, tree.ptn_of[tick_leaf] if tick_leaf else "absent",
                         yeast, tree.ptn_of[yeast_leaf], human, tree.ptn_of[human_leaf],
                         tree.ptn_of[ancestor], tree.nodes[ancestor].event, tree.nodes[ancestor].taxon,
                         sum(tree.nodes[node].event == "DUPLICATION" for node in paths)])


if __name__ == "__main__":
    main()
