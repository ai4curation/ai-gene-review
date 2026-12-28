"""Print PANTHER 19.0 leaf residues aligned to human GPR39 His17 and His19.

Run from the repository root after `just fetch-panther-release`.
"""

import csv
import sys

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR46752"
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    human = tree.find_leaf("UniProtKB:O43194")
    embedding = alignment.embedding(human)
    columns = []
    for position in (17, 19):
        column, = [i for i, (p, certain) in enumerate(embedding) if p == position and certain]
        assert alignment.rows[human][column] == "H"
        columns.append(column)

    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["PANTHER_19.0_leaf", "human_H17_column", "human_H19_column"])
    for node in sorted(alignment.rows, key=lambda node: tree.nodes[node].long_id):
        row = alignment.rows[node]
        writer.writerow([tree.nodes[node].long_id, row[columns[0]], row[columns[1]]])


if __name__ == "__main__":
    main()
