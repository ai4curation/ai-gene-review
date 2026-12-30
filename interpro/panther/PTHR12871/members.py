"""Check human MGAT2 active-site conservation in the pinned PANTHER 19.0 alignment."""

import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

FAMILY = "PTHR12871"
ANCHOR = "Q10469"
# UniProt human MGAT2: two manganese ligands and two positions tested by loss-of-activity substitutions.
SITES = {261: "D", 374: "H", 346: "W", 347: "D"}


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    sequences = release.sequences(FAMILY)
    leaves = sorted(
        tree.leaves_below(tree.root), key=lambda node: tree.leaf(node).accession
    )
    (anchor,) = [node for node in leaves if tree.leaf(node).accession == ANCHOR]
    sequence = sequences[tree.nodes[anchor].long_id]
    mapping = embed_row(alignment[anchor], sequence)
    columns = {}
    for position, residue in SITES.items():
        column = column_of_position(mapping, position)
        if (
            column is None
            or not mapping[column][1]
            or sequence[position - 1] != residue
        ):
            raise ValueError(
                f"Human position {residue}{position} is ambiguous or absent"
            )
        columns[position] = column

    folder = Path(__file__).parent
    by_subfamily = Counter()
    retained = Counter()
    with (folder / "members.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(
            (
                "accession",
                "species",
                "subfamily",
                "leaf",
                "length",
                "aligned",
                *(f"{aa}{pos}" for pos, aa in SITES.items()),
            )
        )
        for node in leaves:
            leaf = tree.leaf(node)
            subfamily = tree.subfamily_of[node]
            row = alignment[node]
            residues = [row[column] for column in columns.values()]
            writer.writerow(
                (
                    leaf.accession,
                    leaf.organism,
                    subfamily,
                    tree.ptn_of[node],
                    len(sequences[tree.nodes[node].long_id]),
                    sum(x.isalpha() for x in row),
                    *("gap" if residue == "-" else residue for residue in residues),
                )
            )
            by_subfamily[subfamily] += 1
            if residues == list(SITES.values()):
                retained[subfamily] += 1
    with (folder / "subfamilies.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(
            (
                "subfamily",
                "leaves",
                "all_four_positions_match_human",
                "least_common_ancestor",
                "all_leaves_below_ancestor",
            )
        )
        for subfamily, count in sorted(by_subfamily.items()):
            members = [n for n in leaves if tree.subfamily_of[n] == subfamily]
            lineage = tree.lineage(members[0])
            common = set(lineage)
            for member in members[1:]:
                common.intersection_update(tree.lineage(member))
            ancestor = max(common, key=lambda node: len(tree.lineage(node)))
            writer.writerow(
                (
                    subfamily,
                    count,
                    retained[subfamily],
                    tree.ptn_of[ancestor],
                    len(tree.leaves_below(ancestor)),
                )
            )


if __name__ == "__main__":
    main()
