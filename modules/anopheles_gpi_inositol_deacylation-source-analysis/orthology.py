"""Read the two mosquito–human ortholog pairs from the PANTHER 19.0 release."""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    release = PantherRelease()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["family", "mosquito", "mosquito_node", "human", "human_node",
                     "common_node", "taxon", "event", "duplications_on_paths"])
    for family, mosquito, human in [
        ("PTHR15495", "A0A1S4H698", "Q75T13"),
        ("PTHR13456", "Q7PSY2", "Q8TCD1"),
    ]:
        tree = release.tree(family)
        left = tree.find_leaf(f"UniProtKB:{mosquito}")
        right = tree.find_leaf(f"UniProtKB:{human}")
        common = tree.mrca(left, right)
        paths = set(tree.path(common, left) + tree.path(common, right))
        duplications = sum(tree.nodes[node].event == "DUPLICATION" for node in paths)
        writer.writerow([family, tree.nodes[left].long_id, tree.ptn_of[left],
                         tree.nodes[right].long_id, tree.ptn_of[right], tree.ptn_of[common],
                         tree.nodes[common].taxon, tree.nodes[common].event, duplications])


if __name__ == "__main__":
    main()
