"""Compare PANTHER 19.0 uS15m sequences across the two children of the root."""

import csv
import sys

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)


def main():
    family = "PTHR46685"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    sequences = release.sequences(family)
    human = tree.find_leaf("UniProtKB:P82914")
    human_row = alignment[human]
    positions = embed_row(human_row, sequences[tree.nodes[human].long_id])
    site = column_of_position(positions, 155)
    if site is None or not positions[site][1] or human_row[site] != "Y":
        raise ValueError("Human Tyr155 is not unambiguously aligned")
    # UniProt annotates the mature human chain from position 58 to 257.
    mature = [
        i for i, (position, unique) in enumerate(positions) if position >= 58 and unique
    ]
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(
        [
            "accession",
            "leaf",
            "root_branch",
            "subfamily",
            "protein_length",
            "human_mature_columns",
            "shared_residues",
            "identical_residues",
            "human_Tyr155_column_1based",
            "aligned_amino_acid",
        ]
    )
    for node, row in sorted(
        alignment.items(), key=lambda item: tree.leaf(item[0]).accession
    ):
        covered = [i for i in mature if row[i].isalpha()]
        branch = next(
            n for n in tree.nodes[tree.root].children if tree.is_ancestor(n, node)
        )
        out.writerow(
            [
                tree.leaf(node).accession,
                tree.ptn_of[node],
                tree.ptn_of[branch],
                tree.subfamily_of[node],
                len(sequences[tree.nodes[node].long_id]),
                len(mature),
                len(covered),
                sum(row[i] == human_row[i] for i in covered),
                site + 1,
                row[site],
            ]
        )


if __name__ == "__main__":
    main()
