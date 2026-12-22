"""Compare KT2440 permeases and their binding protein with reference importers."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
COMPARISONS = {
    "PP_2262": ("G3LHZ0", "G3LHZ1"),
    "PP_2263": ("G3LHZ1", "G3LHZ0"),
    "PP_2264": ("G3LHZ3", "Q795R2", "P0AG80"),
}


def main():
    comparators = SeqIO.to_dict(SeqIO.parse(HERE / "comparators.fasta", "fasta"))
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    print("Target", "Comparator", "Identical", "Residue pairs", "Target length", "Comparator length", sep="\t")
    for gene, accessions in COMPARISONS.items():
        target = SeqIO.read(HERE.parents[1] / gene / f"{gene}-uniprot.txt", "swiss")
        for accession in accessions:
            donor = comparators[accession]
            alignment = aligner.align(target.seq, donor.seq)[0]
            counts = alignment.counts()
            print(target.id, donor.id, counts.identities, counts.identities + counts.mismatches,
                  len(target), len(donor), sep="\t")


if __name__ == "__main__":
    main()
