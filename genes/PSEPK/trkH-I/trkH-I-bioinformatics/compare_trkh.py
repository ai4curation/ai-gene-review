"""Compare the two KT2440 TrkH proteins with the channel in PDB 3PJZ."""
import argparse
from itertools import combinations
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def load(path, accession):
    with path.open() as handle:
        entry = SwissProt.read(handle)
    if entry.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return entry.sequence


def main(donor, first, second):
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    records = [(acc, load(path, acc)) for acc, path in
               [("Q87TN7", donor), ("Q88FX4", first), ("Q88EF8", second)]]
    for (name_a, a), (name_b, b) in combinations(records, 2):
        alignment = aligner.align(a, b)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(f"{name_a} ({len(a)} aa) vs {name_b} ({len(b)} aa): "
              f"{counts.identities}/{paired} identical aligned residues ({counts.identities / paired:.1%}).")
        if name_a == "Q87TN7":
            # Arg468 forms part of the pore constriction in the 3PJZ structure.
            donor_position = 468
            column = next(i for i, pos in enumerate(alignment.indices[0]) if pos == donor_position - 1)
            aligned_index = alignment.indices[1, column]
            target = "a gap" if aligned_index < 0 else f"{name_b} {b[aligned_index]}{aligned_index + 1}"
            print(f"{name_a} {a[donor_position - 1]}{donor_position} aligns to {target}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="Q87TN7 UniProt flat file")
    parser.add_argument("first", type=Path, help="trkH-I UniProt flat file")
    parser.add_argument("second", type=Path, help="trkH-II UniProt flat file")
    args = parser.parse_args()
    main(args.donor, args.first, args.second)
