"""Align the KT2440 channel to the MgtE protein in PDB 2ZY9 (Thermus thermophilus HB8)."""

import argparse
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def sequence(path, accession):
    with path.open() as stream:
        record = SwissProt.read(stream)
    if record.accessions[0] != accession:
        raise ValueError(f"Expected {accession} in {path}")
    return record.sequence


def compare(donor_path, target_path):
    donor = sequence(donor_path, "Q5SMG8")
    target = sequence(target_path, "Q88EJ1")
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(donor, target)[0]
    paired = {i: j for i, j in alignment.indices.T if i >= 0 and j >= 0}
    identical = sum(donor[i] == target[j] for i, j in paired.items())
    print(f"{identical}/{len(paired)} aligned residue pairs are identical "
          f"({identical / len(paired):.1%}).")
    # Positions in Figures 1 and 4 of Hattori et al. (2009), numbered from Met1.
    for position, residue in [(321, "P"), (329, "N"), (432, "D")]:
        if donor[position - 1] != residue:
            raise ValueError(f"Reference residue {residue}{position} has changed")
        j = paired.get(position - 1)
        mapped = "gap" if j is None else f"{target[j]}{j + 1}"
        print(f"{residue}{position} aligns to {mapped}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path, help="Q5SMG8 UniProt text record")
    parser.add_argument("target", type=Path, help="Q88EJ1 UniProt text record")
    args = parser.parse_args()
    compare(args.donor, args.target)
