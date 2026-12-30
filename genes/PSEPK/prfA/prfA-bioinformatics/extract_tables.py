"""Extract the RF1 evidence rows from the published fractionation and footprint tables."""
import csv
from argparse import ArgumentParser
from pathlib import Path

import xlrd


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fractionation", type=Path, help="Ishihama et al., Additional file 2 (XLS)")
    parser.add_argument("footprints", type=Path, help="KT2440 deposited RS-counts.csv")
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()

    sheet = xlrd.open_workbook(args.fractionation).sheet_by_name("Sheet1")
    header = sheet.row_values(0)[:4]
    if header != ["SwissProt ID", "SwissProt accession", "Protein description", "Observed parent ions"]:
        raise ValueError("Unrecognized columns in the fractionation table")
    rf1, = (sheet.row_values(i)[:4] for i in range(1, sheet.nrows)
            if sheet.cell_value(i, 0) == "RF1_ECOLI" and sheet.cell_value(i, 1) == "P07011")
    rf1[3] = format(rf1[3], "g")

    with args.footprints.open(newline="") as src:
        rows = csv.reader(src)
        counts_header = next(rows)
        counts, = (row for row in rows if row and row[0] == "PP_0733")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (args.output_dir / "Ishihama-Table-S2.tsv").open("w", newline="") as out:
        csv.writer(out, delimiter="\t", lineterminator="\n").writerows((header, rf1))
    with (args.output_dir / "RS-counts.csv").open("w", newline="") as out:
        csv.writer(out, lineterminator="\n").writerows((counts_header, counts))


if __name__ == "__main__":
    main()
