"""Read the release 19 uS9 alignment and distinguish model sites from extensions."""

import csv
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment, column_of_position
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    tree = release.tree("PTHR21569")
    sequences = release.sequences("PTHR21569")
    alignment = FamilyAlignment(tree, release.alignment("PTHR21569"), sequences)
    human = tree.find_leaf("UniProtKB:P82933")
    positions = {54: "F", 55: "V", 377: "R", 396: "R"}
    sequence = sequences[tree.nodes[human].long_id]
    columns = {}
    for pos, expected in positions.items():
        assert sequence[pos - 1] == expected
        col = column_of_position(alignment.embedding(human), pos)
        if col is not None and alignment.embedding(human)[col][1]:
            columns[pos] = col
    with Path(__file__).with_name("family.tsv").open("w") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["accession", "species", "subfamily", "leaf", "MRCA_with_human_MRPS9",
                         "length", *[f"{aa}{pos}" for pos, aa in positions.items()]])
        for leaf in sorted(tree.leaves_below(tree.root), key=lambda n: tree.nodes[n].long_id):
            key = tree.nodes[leaf].long_id
            writer.writerow([key.rsplit("UniProtKB=", 1)[1], tree.leaf(leaf).organism,
                             tree.subfamily_of[leaf], tree.ptn_of[leaf],
                             tree.ptn_of[tree.mrca(human, leaf)], len(sequences[key]),
                             *[alignment.rows[leaf][columns[pos]].upper()
                               if pos in columns else "outside model" for pos in positions]])


if __name__ == "__main__":
    main()
