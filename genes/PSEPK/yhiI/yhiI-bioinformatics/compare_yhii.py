"""Align KT2440 YhiI and its E. coli counterpart and locate hydrophobic windows."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.SeqUtils.ProtParamData import kd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ec_record", type=Path, help="P37626 UniSave entry version 152")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "yhiI-uniprot.txt", "swiss")
    donor = SeqIO.read(args.ec_record, "swiss")
    if (target.id, donor.id) != ("Q88CH5", "P37626"):
        raise ValueError("Expected Q88CH5 and P37626")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    counts = aligner.align(target.seq, donor.seq)[0].counts()
    print(f"Identical: {counts.identities}; paired: {counts.identities + counts.mismatches}")
    for record in (target, donor):
        scores = [(sum(kd[aa] for aa in record.seq[i:i+19]) / 19, i+1)
                  for i in range(len(record)-18)]
        score, start = max(scores)
        print(f"{record.id} ({len(record)} aa): strongest 19-aa window {start}-{start+18}, {score:.2f}")
        print("Highest score among windows starting after residue 30:",
              f"{max(score for score, start in scores if start > 30):.2f}")


if __name__ == "__main__":
    main()
