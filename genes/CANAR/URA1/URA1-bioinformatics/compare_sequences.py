"""Compare two cached UniProt flat files using a global protein alignment."""

import argparse
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("ortholog", type=Path)
    args = parser.parse_args()
    target = SeqIO.read(args.target, "swiss")
    ortholog = SeqIO.read(args.ortholog, "swiss")

    aligner = PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target.seq, ortholog.seq)[0]
    counts = alignment.counts()
    paired = counts.identities + counts.mismatches
    print(f"{target.id}: {len(target)} residues")
    print(f"{ortholog.id}: {len(ortholog)} residues")
    print(f"{alignment.length} alignment columns")
    print(f"{counts.identities} identical residues across {paired} paired positions")


if __name__ == "__main__":
    main()
