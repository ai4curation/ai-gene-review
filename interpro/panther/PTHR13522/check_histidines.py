"""Count residues aligned to the USB1 catalytic histidines in PANTHER 19.0."""

from collections import Counter
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    family = "PTHR13522"
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"{family} is missing from the PANTHER release")

    human = tree.find_leaf("UniProtKB:Q9BQ65")
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    embedding = alignment.embedding(human) if human is not None else None
    if embedding is None:
        raise ValueError("The human reference sequence could not be aligned")

    positions = (120, 208)
    columns = {
        position: column
        for column, (position, aligned) in enumerate(embedding)
        if aligned and position in positions
    }
    if set(columns) != set(positions):
        raise ValueError("A reference position is missing from the alignment")
    print("One-based columns:", *(columns[position] + 1 for position in positions))

    totals = Counter()
    for branch in tree.nodes[tree.root].children:
        counts = Counter()
        for leaf in tree.leaves_below(branch):
            row = alignment.rows[leaf]
            pair = "".join(row[columns[position]].upper() for position in positions)
            counts[pair] += 1
            if pair != "HH":
                print(tree.ptn_of[leaf], tree.leaf(leaf).accession, pair)
        print(tree.ptn_of[branch], dict(sorted(counts.items())))
        totals.update(counts)
    print(f"HH: {totals['HH']} of {totals.total()} leaves")


if __name__ == "__main__":
    main()
