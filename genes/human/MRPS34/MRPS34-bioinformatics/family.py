"""Map human mS34 positions and the mouse L68 site in the PANTHER 19.0 alignment."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main(database):
    release = PantherRelease(database)
    family = "PTHR28589"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    by_accession = {tree.leaf(n).accession: n for n in leaves}
    subfamily, = {tree.subfamily_of[n] for n in leaves}
    aligned = release.alignment(family)
    sequences = {key.split("UniProtKB=")[-1]: seq for key, seq in release.sequences(family).items()}
    print(f"{tree.ptn_of[tree.root]} contains {len(leaves)} reference sequences, all in {subfamily}.")
    for branch in tree.nodes[tree.root].children:
        subset = tree.leaves_below(branch)
        exemplar = [tree.leaf(n).accession for n in subset if tree.leaf(n).accession in
                    ("P82930", "Q9JIK9", "P82929", "Q55FH5", "Q9VV39")]
        unit = "leaf" if len(subset) == 1 else "leaves"
        print(f"{tree.ptn_of[branch]}: {len(subset)} {unit}; reference accessions {', '.join(sorted(exemplar))}.")
    def column(accession, position):
        return column_of_position(embed_row(aligned[by_accession[accession]], sequences[accession]), position)
    for position in (68, 99, 136):
        col = column("P82930", position)
        if col is None:
            raise ValueError(f"Unmapped P82930 position {position}")
        if position == 68:
            if column("Q9JIK9", 68) != col or aligned[by_accession["Q9JIK9"]][col] != "L":
                raise ValueError("Mouse Leu68 does not align with human residue 68")
            print(f"Q9JIK9 Leu68 and P82930 {aligned[by_accession['P82930']][col]}68 share alignment column {col+1}.")
        counts = Counter(aligned[n][col] for n in leaves)
        residues = ", ".join(f"{aa}={count}" for aa, count in sorted(counts.items()))
        print(f"P82930 {sequences['P82930'][position-1]}{position}, alignment column {col+1}, n={len(leaves)}: {residues}.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    main(parser.parse_args().database)
