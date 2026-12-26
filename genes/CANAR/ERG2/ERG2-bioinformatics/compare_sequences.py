"""Reproduce the two global Erg2 comparisons and B8441 hydropathy maximum."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.SeqUtils import ProtParamData

HERE = Path(__file__).resolve().parent


def main():
    target = SeqIO.read(HERE.parent / "ERG2-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5

    for donor in SeqIO.parse(HERE / "orthologs.fasta", "fasta"):
        alignment = aligner.align(target.seq, donor.seq)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(f"B8441 Erg2 and {donor.id} have {counts.identities} identical residues "
              f"in {paired} paired positions. Lengths: {len(target)}, {len(donor)}.")

    width = 19
    windows = [str(target.seq[i:i + width]) for i in range(len(target) - width + 1)]
    means = [sum(ProtParamData.kd[residue] for residue in window) / width
             for window in windows]
    first = means.index(max(means))
    print(f"The most hydrophobic {width}-residue window starts at position {first + 1} "
          f"and ends at {first + width} ({windows[first]}, mean {means[first]:.2f}).")


if __name__ == "__main__":
    main()
