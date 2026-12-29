"""Extract MRPL3 entries from the three original study supplements."""

import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd


def emit(*args):
    print(*args, sep="\t")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("castello", "baltz", "mitocop"):
        p.add_argument("--" + name, type=Path, required=True)
    args = p.parse_args()
    for name, path in vars(args).items():
        emit(name, "sha256", sha256(path.read_bytes()).hexdigest())

    sheet = xlrd.open_workbook(args.castello).sheet_by_name("HeLa mRNA interactome.txt")
    headers = sheet.row_values(0)
    for i in range(1, sheet.nrows):
        row = dict(zip(headers, sheet.row_values(i)))
        if row["Symbol"] == "MRPL3":
            emit(
                "PMID:22658674 Table S1",
                sheet.name,
                f"row {i + 1}",
                *(f"{k}={row[k]}" for k in headers),
            )

    sheet = xlrd.open_workbook(args.baltz).sheet_by_name("identified proteins")
    for i in range(1, sheet.nrows):
        row = sheet.row_values(i)
        if row[4] == "MRPL3":
            emit("PMID:22681889 Table S1", sheet.name, f"row {i+1}",
                 "class " + row[1], *row[2:6], row[11])
    mito = openpyxl.load_workbook(args.mitocop, read_only=True, data_only=True)
    for sheet in mito.worksheets[1:3]:
        for i, row in enumerate(sheet.values, 1):
            if sheet == mito.worksheets[1] and row[12] == "MRPL3":
                emit(
                    "PMID:34800366 Table S1",
                    sheet.title,
                    f"row {i}",
                    "MRPL3",
                    f"group {row[0]}",
                    f"identified={row[1] if row[1] is not None else 'blank'}",
                    row[2],
                )
            elif sheet == mito.worksheets[2] and row[2] == "MRPL3":
                emit(
                    "PMID:34800366 Table S1",
                    sheet.title,
                    f"row {i}",
                    "MRPL3",
                    row[0],
                    row[1],
                )


if __name__ == "__main__":
    main()
