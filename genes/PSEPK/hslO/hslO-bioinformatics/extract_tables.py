"""Extract the two Hsp33 records from the published proteomics workbooks."""
import argparse
import csv
from pathlib import Path

import openpyxl
import xlrd


def export(filename, header, rows, accession):
    matches = [row for row in rows if accession in row]
    if len(matches) != 1:
        raise ValueError(f"Expected one record for {accession}, found {len(matches)}")
    with Path(__file__).with_name(filename).open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerows([header, matches[0]])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ishihama", type=Path, help="Ishihama et al., Table S2 (.xls)")
    parser.add_argument("weimer", type=Path, help="Weimer et al., Table S1 (.xlsx)")
    args = parser.parse_args()

    sheet = xlrd.open_workbook(args.ishihama).sheet_by_name("Sheet1")
    export("Ishihama-Table-S2.tsv", sheet.row_values(0)[:3],
           (sheet.row_values(i)[:3] for i in range(1, sheet.nrows)), "P45803")

    workbook = openpyxl.load_workbook(args.weimer, read_only=True, data_only=True)
    try:
        rows = workbook["Add. File_2_Tab1"].values
        header = next(row for row in rows if "Accession" in row)
        columns = ["Gene Name", "PP_Number", "Accession", "Protein name",
                   "LFQ(log2)_CTRL_01", "LFQ(log2)_CTRL_02", "LFQ(log2)_CTRL_03"]
        indices = [header.index(column) for column in columns]
        export("Weimer-Table-S1.tsv", columns,
               ([row[i] for i in indices] for row in rows), "Q88R81")
    finally:
        workbook.close()


if __name__ == "__main__":
    main()
