"""Compare the predicted mature chains of PP_2821 and the two KT2440 PstS proteins."""
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def mature_chain(gene):
    folder = Path(__file__).resolve().parents[2] / gene
    record = SeqIO.read(folder / f"{gene}-uniprot.txt", "swiss")
    signal, = (feature for feature in record.features if feature.type == "SIGNAL")
    return record.seq[signal.location.end:]


def main():
    query = mature_chain("PP_2821")
    aligner = Align.PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-11, extend_gap_score=-1)
    print("Gene", "Query length", "Comparator length", "Query span", "Comparator span", "Identical",
          "Residue pairs", sep="\t")
    for gene in ("pstS", "PP_5329"):
        other = mature_chain(gene)
        hit = aligner.align(query, other)[0]
        q, s = hit.aligned
        counts = hit.counts()
        print(gene, len(query), len(other), f"{q[0, 0] + 1}-{q[-1, 1]}",
              f"{s[0, 0] + 1}-{s[-1, 1]}", counts.identities, counts.identities + counts.mismatches, sep="\t")


if __name__ == "__main__":
    main()
