"""Compare the KT2440 and E. coli RF2 sequences, including their diagnostic motifs."""
import re
from argparse import ArgumentParser
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ecoli", type=Path, help="E. coli K-12 UniProtKB P07012 flat file")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "prfB-uniprot.txt", "swiss")
    donor = SeqIO.read(args.ecoli, "swiss")
    if (target.id, donor.id) != ("A0A140FW22", "P07012"):
        raise ValueError("Expected A0A140FW22 and P07012")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target.seq, donor.seq)[0]
    counts = alignment.counts()
    print(f"{counts.identities} identical in {counts.identities + counts.mismatches} paired residues")
    for motif in ("SPF", "GGQ"):
        matches = list(re.finditer(motif, str(donor.seq)))
        for match in matches:
            indices = alignment.inverse_indices[1][match.start():match.end()]
            if min(indices) < 0:
                continue
            positions = alignment.indices[0][indices]
            if min(positions) < 0:
                continue
            observed = "".join(target.seq[int(i)] for i in positions)
            print(f"{donor.id} {match.start()+1}-{match.end()} {match.group()} | "
                  f"{target.id} {positions[0]+1}-{positions[-1]+1} {observed}")


if __name__ == "__main__":
    main()
