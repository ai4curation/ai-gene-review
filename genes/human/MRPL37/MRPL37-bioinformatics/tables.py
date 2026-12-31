"""Extract MRPL37 entries from the three original study supplements."""

import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd


def emit(*args):
    print(*args, sep="\t")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("castello", "rbdmap", "mitocop"):
        p.add_argument("--" + name, type=Path, required=True)
    args = p.parse_args()
    for name, path in vars(args).items():
        emit(name, "sha256", sha256(path.read_bytes()).hexdigest())

    sheet = xlrd.open_workbook(args.castello).sheet_by_name("HeLa mRNA interactome.txt")
    headers = sheet.row_values(0)
    for i in range(1, sheet.nrows):
        row = dict(zip(headers, sheet.row_values(i)))
        if row["Symbol"] == "MRPL37":
            emit(
                "PMID:22658674 Table S1",
                sheet.name,
                f"row {i + 1}",
                *(f"{k}={row[k]}" for k in headers),
            )

    rbd = openpyxl.load_workbook(args.rbdmap, read_only=True, data_only=True)
    for sheet in rbd:
        hits = 0
        for i, row in enumerate(sheet.values, 1):
            if tuple(row[:3]) != ("ENSG00000116221", "Q9BZE1", "MRPL37"):
                continue
            hits += 1
            if sheet.title in ("RBDpep", "CandidateRBDpep"):
                emit(
                    "PMID:27453046 Table S1",
                    sheet.title,
                    f"row {i}",
                    *row[:8],
                    "extended region",
                    *row[10:13],
                )
        emit("PMID:27453046 Table S1", sheet.title, "Q9BZE1", f"{hits} matching rows")
    mito = openpyxl.load_workbook(args.mitocop, read_only=True, data_only=True)
    for sheet in mito.worksheets[1:3]:
        for i, row in enumerate(sheet.values, 1):
            if sheet == mito.worksheets[1] and row[12] == "MRPL37":
                emit(
                    "PMID:34800366 Table S1",
                    sheet.title,
                    f"row {i}",
                    "MRPL37",
                    f"group {row[0]}",
                    f"identified={row[1] if row[1] is not None else 'blank'}",
                    row[2],
                )
            elif sheet == mito.worksheets[2] and row[2] == "MRPL37":
                emit(
                    "PMID:34800366 Table S1",
                    sheet.title,
                    f"row {i}",
                    "MRPL37",
                    row[0],
                    row[1],
                )


if __name__ == "__main__":
    main()
