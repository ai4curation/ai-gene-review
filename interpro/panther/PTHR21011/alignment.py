"""Map the human bS6m cluster ligand onto PANTHER 19.0 family PTHR21011."""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    release = PantherRelease()
    family = "PTHR21011"
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    human = tree.find_leaf("UniProtKB:P82932")
    human_row = alignment[human]
    positions = embed_row(human_row, sequences[tree.nodes[human].long_id])
    column = column_of_position(positions, 105)
    if column is None or not positions[column][1] or human_row[column] != "C":
        raise ValueError("Cannot map human Cys105 uniquely")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["accession", "organism", "leaf", "root_branch", "subfamily",
                     "in_plant_transfer_branch", "alignment_column_1based", "aligned_residue"])
    plant_branch = tree.an_of["PTN001464205"]
    for node, row in sorted(alignment.items(), key=lambda pair: tree.leaf(pair[0]).accession):
        leaf = tree.leaf(node)
        branch = tree.lineage(node)[1]
        writer.writerow([leaf.accession, leaf.organism, tree.ptn_of[node], tree.ptn_of[branch],
                         tree.subfamily_of[node], tree.is_ancestor(plant_branch, node), column + 1,
                         row[column]])


if __name__ == "__main__":
    main()
