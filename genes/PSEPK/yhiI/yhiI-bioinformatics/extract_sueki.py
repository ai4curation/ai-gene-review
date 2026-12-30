"""Extract the E. coli YhiI localization record from Sueki et al., Table S3."""
import argparse
import csv
import sys

from openpyxl import load_workbook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", help="mSystems.00808-19-st003.xlsx")
    args = parser.parse_args()
    book = load_workbook(args.workbook, read_only=True, data_only=True)
    try:
        rows = iter(book["Average ratio and clustering"].values)
        header = next(rows)
        fields = ("gene_name", "protein_id", "kmeans_rep", "kmeans_rep2",
                  "kmeans_reps_mismatch", "localization (sucrose gradient)")
        indices = [header.index(name) for name in fields]
        accession = header.index("protein_id")
        matches = [row for row in rows if row[accession] == "P37626"]
        if len(matches) != 1:
            raise ValueError(f"Expected one P37626 record, found {len(matches)}")
        writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerow(matches[0][index] for index in indices)
    finally:
        book.close()


if __name__ == "__main__":
    main()
