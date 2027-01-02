"""Compare UniProt homologs across the SUI1 domain annotated on KT2440 YciH."""

import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("homologs", nargs="+", type=Path, help="UniProt text records")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "yciH-uniprot.txt", "swiss")
    domain, = [
        feature.location for feature in target.features
        if feature.type == "DOMAIN" and feature.qualifiers.get("note") == "SUI1"
    ]
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    for path in args.homologs:
        homolog = SeqIO.read(path, "swiss")
        alignment = aligner.align(target.seq, homolog.seq)[0]
        pairs = [(i, j) for i, j in alignment.indices.T if domain.start <= i < domain.end and j >= 0]
        identical = sum(target.seq[i] == homolog.seq[j] for i, j in pairs)
        print(
            f"Within {target.id} residues {domain.start + 1}–{domain.end}, "
            f"{homolog.id} aligns at {len(pairs)} of {len(domain)} positions "
            f"with {identical} identities."
        )


if __name__ == "__main__":
    main()
