"""Compare the three KT2440 Tct subunits with the published citrate systems."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
PSEPK = HERE.parents[1]
PAIRS = [
    ("PP_1416", "A0A0H2Z7A0"),
    ("PP_1417", "A0A0H2Z5W9"),
    ("PP_1418", "A0A0H2Z6Z0"),
    ("PP_1418", "Q9FA46"),
]


def main():
    donors = SeqIO.to_dict(SeqIO.parse(HERE / "reference_subunits.fasta", "fasta"))
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5

    print("KT2440\tReference\tIdentical\tPaired\tIdentity\tKT2440 coverage\tReference coverage")
    for locus, accession in PAIRS:
        target = SeqIO.read(PSEPK / locus / f"{locus}-uniprot.txt", "swiss").seq
        donor = donors[accession].seq
        alignment = aligner.align(target, donor)[0]
        counts = alignment.counts()
        paired = counts.identities + counts.mismatches
        print(f"{locus}\t{accession}\t{counts.identities}\t{paired}\t"
              f"{counts.identities / paired:.1%}\t{paired / len(target):.1%}\t"
              f"{paired / len(donor):.1%}")


if __name__ == "__main__":
    main()
