"""Map reference sites and aligned blocks onto FASTA queries using local BLOSUM62."""

import argparse
import csv
import sys

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", help="Single UniProt/Swiss-Prot flat-file record")
    parser.add_argument("queries", help="FASTA file with one or more query sequences")
    parser.add_argument("--sites", nargs="+", type=int, required=True,
                        help="One-based reference positions to map")
    args = parser.parse_args()
    reference = SeqIO.read(args.reference, "swiss")
    if any(pos < 1 or pos > len(reference) for pos in args.sites):
        parser.error("Site positions must lie within the reference sequence.")

    aligner = Align.PairwiseAligner(mode="local",
                                    substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                    open_gap_score=-11, extend_gap_score=-1)
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    sites = [f"{reference.seq[pos - 1]}{pos}" for pos in args.sites]
    writer.writerow(["reference", "query", "query_length", "reference_blocks", *sites])
    for query in SeqIO.parse(args.queries, "fasta"):
        alignment = next(iter(aligner.align(reference.seq, query.seq)), None)
        if alignment is None:
            raise ValueError(f"No local alignment for {query.id}")
        blocks = ",".join(f"{start + 1}-{end}" for start, end in alignment.aligned[0])
        mapping = dict(zip(*alignment.indices))
        residues = []
        for pos in args.sites:
            index = mapping.get(pos - 1, -1)
            residues.append(f"{query.seq[index]}{index + 1}" if index >= 0 else "unaligned")
        writer.writerow([reference.id, query.id, len(query), blocks, *residues])


if __name__ == "__main__":
    main()
