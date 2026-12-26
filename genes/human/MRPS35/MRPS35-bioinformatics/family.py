"""Map human mS35 mRNA contact and the two root lineages in the PANTHER 19.0 alignment."""

from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)


def main(database):
    release = PantherRelease(database)
    family = "PTHR13490"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    by_accession = {tree.leaf(n).accession: n for n in leaves}
    (subfamily,) = {tree.subfamily_of[n] for n in leaves}
    aligned = release.alignment(family)
    sequences = {
        key.split("UniProtKB=")[-1]: seq
        for key, seq in release.sequences(family).items()
    }
    print(
        f"{tree.ptn_of[tree.root]} contains {len(leaves)} reference sequences, all in {subfamily}."
    )
    for branch in tree.nodes[tree.root].children:
        subset = tree.leaves_below(branch)
        exemplar = [
            tree.leaf(n).accession
            for n in subset
            if tree.leaf(n).accession
            in ("P82673", "Q03976", "Q2YDF6", "Q1K5Z0", "A0A1P8B5A6", "Q9LJQ6")
        ]
        unit = "leaf" if len(subset) == 1 else "leaves"
        print(
            f"{tree.ptn_of[branch]}: {len(subset)} {unit}; reference accessions {', '.join(sorted(exemplar))}."
        )

    def column(accession, position):
        return column_of_position(
            embed_row(aligned[by_accession[accession]], sequences[accession]), position
        )

    for position in (45,):
        col = column("P82673", position)
        if col is None:
            raise ValueError(f"Unmapped P82673 position {position}")
        counts = Counter(aligned[n][col] for n in leaves)
        for accession in ("Q03976", "Q1K5Z0"):
            print(
                f"At human E45 the aligned residue for {accession} is {aligned[by_accession[accession]][col]}."
            )
        residues = ", ".join(f"{aa}={count}" for aa, count in sorted(counts.items()))
        print(
            f"P82673 {sequences['P82673'][position - 1]}{position}, alignment column {col + 1}, n={len(leaves)}: {residues}."
        )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    main(parser.parse_args().database)
