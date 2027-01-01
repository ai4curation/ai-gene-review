"""Align the two PF06877 sequences from the archived UniProt query."""

import csv
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    source = Path(__file__).with_name("PF06877.tsv")
    with source.open() as handle:
        seqs = {r["Entry"]: r["Sequence"] for r in csv.DictReader(handle, delimiter="\t")}
    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(seqs["Q88LT7"], seqs["P0AF90"])[0]
    target, donor = alignment[0], alignment[1]
    pairs = [(a, b) for a, b in zip(target, donor) if "-" not in (a, b)]
    matches = sum(a == b for a, b in pairs)
    print(f"{matches}/{len(pairs)} paired residues identical ({100 * matches / len(pairs):.1f}%)")
    print("Q88LT7", target)
    print("P0AF90", donor)


if __name__ == "__main__":
    main()
