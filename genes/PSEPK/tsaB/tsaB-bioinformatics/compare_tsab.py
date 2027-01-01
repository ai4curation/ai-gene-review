"""Compare KT2440 TsaB with the experimental donor, the grafted leaf and TsaD."""
import argparse
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", type=Path, help="Directory with P76256.txt, Q9HXV5.txt and Q88QU6.txt")
    args = parser.parse_args()
    query = SeqIO.read(Path(__file__).resolve().parents[1] / "tsaB-uniprot.txt", "swiss")
    aligner = Align.PairwiseAligner(
        mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10, extend_gap_score=-0.5,
    )
    print("query\treference\tquery_length\treference_length\tpaired\tidentical")
    for accession in ("P76256", "Q9HXV5", "Q88QU6"):
        ref = SeqIO.read(args.records / f"{accession}.txt", "swiss")
        if query.id != "Q88MR3" or ref.id != accession:
            raise ValueError("Unexpected UniProt accession")
        alignment = aligner.align(query.seq, ref.seq)[0]
        pairs = [(a, b) for a, b in zip(alignment[0], alignment[1]) if a != "-" and b != "-"]
        print(query.id, accession, len(query), len(ref), len(pairs), sum(a == b for a, b in pairs), sep="\t")


if __name__ == "__main__":
    main()
