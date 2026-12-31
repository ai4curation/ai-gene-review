"""Extract human MRPL11 and RPL12 from the original Castello and Baltz Table S1 workbooks."""

import argparse
import csv
import hashlib
import sys
from pathlib import Path

import xlrd


def open_table(path, expected_hash, sheet):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError(f"Unexpected workbook version: {path}")
    return xlrd.open_workbook(file_contents=data).sheet_by_name(sheet)


def protein_row(sheet, symbol_column, symbol):
    matches = [
        i for i in range(sheet.nrows) if sheet.cell_value(i, symbol_column) == symbol
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one {symbol} row in {sheet.name}, found {len(matches)}"
        )
    index = matches[0]
    return index + 1, sheet.row_values(index)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("castello", type=Path, help="PMID:22658674, Table S1 (.xls)")
    parser.add_argument("baltz", type=Path, help="PMID:22681889, Table S1 (.xls)")
    args = parser.parse_args()
    castello = open_table(
        args.castello,
        "5597b8c3690f652d31f419df9e0c4866d08ab8680526425f9768bfb53bc83a3b",
        "HeLa mRNA interactome.txt",
    )
    baltz = open_table(
        args.baltz,
        "9a41f6a82fb688fa3bd3437030c9ea6be460e2eafb85b532babb331fe577553e",
        "identified proteins",
    )
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(
        [
            "paper",
            "worksheet",
            "row",
            "symbol",
            "RefSeq",
            "protein_or_gene_id",
            "classification",
            "measurement",
        ]
    )
    index, row = protein_row(castello, 1, "MRPL11")
    writer.writerow(
        [
            "PMID:22658674",
            castello.name,
            index,
            row[1],
            row[7],
            row[0],
            row[2],
            f"IdentifiedCL={row[3]} | IdentifiedControl={row[4]}",
        ]
    )
    for symbol in ("MRPL11", "RPL12"):
        index, row = protein_row(baltz, 4, symbol)
        writer.writerow(
            [
                "PMID:22681889",
                baltz.name,
                index,
                row[4],
                row[3].strip(),
                row[5],
                f"Class {row[1]}",
                f"mean log2FC={row[9]}",
            ]
        )


if __name__ == "__main__":
    main()
