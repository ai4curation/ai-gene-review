"""Align YhhJ orthologs and extract the donor's experimental fractionation calls."""
import argparse
import csv
from pathlib import Path
import sys

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from openpyxl import load_workbook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("donor", type=Path)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    target = SeqIO.read(root / "yhhJ-uniprot.txt", "swiss")
    donor = SeqIO.read(args.donor, "swiss")
    if (target.id, donor.id) != ("Q88CH3", "P0AGH1"):
        raise ValueError("Expected KT2440 Q88CH3 and E. coli P0AGH1")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    counts = aligner.align(target.seq, donor.seq)[0].counts()
    print(f"{counts.identities} identities in {counts.identities + counts.mismatches} paired residues",
          file=sys.stderr)
    fields = ("gene_name", "protein_id", "kmeans_rep", "kmeans_rep2",
              "kmeans_reps_mismatch", "localization (sucrose gradient)")
    book = load_workbook(args.workbook, read_only=True, data_only=True)
    try:
        rows = iter(book["Average ratio and clustering"].values)
        header = next(rows)
        indices = [header.index(field) for field in fields]
        matches = [row for row in rows if row[indices[1]] == donor.id]
        if len(matches) != 1:
            raise ValueError(f"Expected one Table S3 row for {donor.id}, found {len(matches)}")
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerow(matches[0][index] for index in indices)
    finally:
        book.close()


if __name__ == "__main__":
    main()
