# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85"]
# ///
"""Compare two archived protein sequences by end-to-end affine-gap alignment."""

import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def protein_aligner():
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    return aligner


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("deposit", type=Path)
    parser.add_argument("representative", type=Path)
    args = parser.parse_args()
    proteins = [SeqIO.read(path, "fasta") for path in (args.deposit, args.representative)]
    for protein in proteins:
        print(f"{protein.id}: {len(protein)} aa; N7={protein.seq[:7]}; C7={protein.seq[-7:]}")

    alignments = protein_aligner().align(proteins[0].seq, proteins[1].seq)
    print(f"Optimal global alignments: {len(alignments)}; score: {alignments.score:g}")
    for index, alignment in enumerate(alignments, start=1):
        counts = alignment.counts()
        columns = alignment.length
        print(f"Alignment {index}: {counts.identities}/{columns} identities "
              f"({counts.identities / columns:.2%}), {counts.mismatches} mismatches, "
              f"{counts.gaps} gap columns.")
        print(str(alignment).rstrip())


if __name__ == "__main__":
    main()
