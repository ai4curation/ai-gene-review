"""Map a one-based reference position across optimal global protein alignments."""

import argparse
import csv
from pathlib import Path

from Bio.Align import PairwiseAligner, substitution_matrices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help="UniProt TSV with Entry and Sequence columns")
    parser.add_argument("reference")
    parser.add_argument("position", type=int)
    parser.add_argument("queries", nargs="+")
    args = parser.parse_args()
    with args.table.open() as source:
        rows = csv.DictReader((line for line in source if not line.startswith("#")), delimiter="\t")
        sequences = {row["Entry"]: row["Sequence"] for row in rows}
    if any(key not in sequences for key in [args.reference, *args.queries]):
        parser.error("An accession is missing from the input table")
    reference = sequences[args.reference]
    if not 1 <= args.position <= len(reference):
        parser.error("Reference position is outside its sequence")
    index = args.position - 1
    matrix = substitution_matrices.load("BLOSUM62")
    print("reference", "site", "query", "gap_open", "optimal_alignments", "mapped_sites", sep="\t")
    for query in args.queries:
        sequence = sequences[query]
        for gap_open in (-10, -12):
            aligner = PairwiseAligner(mode="global", substitution_matrix=matrix,
                                      open_gap_score=gap_open, extend_gap_score=-1)
            alignments = aligner.align(reference, sequence)
            sites = set()
            for alignment in alignments:
                column = alignment.inverse_indices[0][index]
                residue = alignment.indices[1, column]
                sites.add("gap" if residue < 0 else f"{sequence[residue]}{residue + 1}")
            print(args.reference, f"{reference[index]}{args.position}", query, gap_open,
                  len(alignments), ",".join(sorted(sites)), sep="\t")


if __name__ == "__main__":
    main()
