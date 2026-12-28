"""Report identities over global alignment columns, including terminal gaps."""

from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
PSEPK = HERE.parents[1]


def main():
    reference = SeqIO.read(HERE / "P39835-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    print("Locus\tReference\tIdentities\tAlignment columns")
    for locus, gene in (("PP_3417", "gntT"), ("PP_0652", "PP_0652")):
        target = SeqIO.read(PSEPK / gene / f"{gene}-uniprot.txt", "swiss")
        alignment = aligner.align(reference.seq, target.seq)[0]
        print(f"{locus}\t{reference.id}\t{alignment.counts().identities}\t{alignment.length}")


if __name__ == "__main__":
    main()
