"""Print full-length alignments and the Gts permease topology evidence."""
from pathlib import Path

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices

HERE = Path(__file__).resolve().parent
PSEPK = HERE.parents[1]


def record(gene):
    return SeqIO.read(PSEPK / gene / f"{gene}-uniprot.txt", "swiss")


def main():
    donors = SeqIO.to_dict(SeqIO.parse(HERE / "comparators.fasta", "fasta"))
    aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                              open_gap_score=-10, extend_gap_score=-0.5)
    for gene, accession in [("oprB-I", "A5VZA8"), ("oprB-II", "A5VZA8"), ("gtsA", "H7BRJ8")]:
        target = record(gene)
        donor = donors[accession]
        assert target.id != donor.id
        alignment = aligner.align(target.seq, donor.seq)[0]
        counts = alignment.counts()
        pairs = counts.identities + counts.mismatches
        print(f"{gene} ({target.id}) versus {accession}: {counts.identities}/{pairs} identical "
              f"residue pairs in {alignment.length} alignment columns.")
        if counts.mismatches == 1 and counts.gaps == 0:
            pos = next(i for i, (a, b) in enumerate(zip(target.seq, donor.seq)) if a != b)
            print(f"Precursor position {pos + 1}: {target.seq[pos]} in {target.id}, "
                  f"{donor.seq[pos]} in {accession}.")
    for gene in ["gtsB", "gtsC"]:
        target = record(gene)
        spans = [f"{int(f.location.start) + 1}–{int(f.location.end)}"
                 for f in target.features if f.type == "TRANSMEM"]
        print(f"{gene} ({target.id}) has {len(spans)} predicted transmembrane segments "
              f"in the KT2440 UniProt record ({', '.join(spans)}).")


if __name__ == "__main__":
    main()
