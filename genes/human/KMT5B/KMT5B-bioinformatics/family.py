"""Map the five assayed human KMT5B pocket positions in PANTHER release 19.0."""

import csv
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment, column_of_position
from ai_gene_review.etl.panther_release import PantherRelease

DIRECTORY = Path(__file__).resolve().parent
FAMILY = "PTHR12977"
ANCHOR = "Q4FZB7"
SITES = {229: "G", 251: "S", 264: "W", 281: "F", 311: "F"}


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    sequences = release.sequences(FAMILY)
    alignment = FamilyAlignment(tree, release.alignment(FAMILY), sequences)
    human = tree.find_leaf("UniProtKB:" + ANCHOR)
    embedding = alignment.embedding(human)
    columns = {}
    for position, expected in SITES.items():
        column = column_of_position(embedding, position)
        if column is None or not embedding[column][1] or alignment.rows[human][column].upper() != expected:
            raise ValueError(f"Human site {expected}{position} does not map to the model")
        columns[position] = column
    with (DIRECTORY / "family.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(["accession", "species", "subfamily", "leaf", "mrca_with_human_KMT5B",
                         "sequence_length", *[f"{aa}{p}" for p, aa in SITES.items()]])
        for leaf in sorted(tree.leaves_below(tree.root), key=lambda node: tree.nodes[node].long_id):
            key = tree.nodes[leaf].long_id
            sequence = sequences[key]
            accession = key.rsplit("UniProtKB=", 1)[1]
            writer.writerow([accession, tree.leaf(leaf).organism, tree.subfamily_of[leaf],
                             tree.ptn_of[leaf], tree.ptn_of[tree.mrca(human, leaf)], len(sequence),
                             *[alignment.rows[leaf][c].upper() for c in columns.values()]])


if __name__ == "__main__":
    main()
