"""Compare the KT2440 receptors and permeases with the native Tau and Ssu paralogs."""
from pathlib import Path
from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    genes = Path(__file__).resolve().parents[2]
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    for target, paralogs in (("PP_0170", ("ssuA", "tauA")), ("PP_0172", ("ssuC", "tauC"))):
        source = SeqIO.read(genes / target / f"{target}-uniprot.txt", "swiss")
        for paralog in paralogs:
            reference = SeqIO.read(genes / paralog / f"{paralog}-uniprot.txt", "swiss")
            counts = aligner.align(source.seq, reference.seq)[0].counts()
            print(f"{target} and {paralog} ({reference.id}) share {counts.identities}/"
                  f"{counts.identities + counts.mismatches} identical aligned residue pairs.")


if __name__ == "__main__":
    main()
