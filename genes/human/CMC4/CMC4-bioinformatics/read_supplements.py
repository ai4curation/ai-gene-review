"""Print selected CMC4 data and original column headings from three primary supplements.

Run with Python, openpyxl and xlrd. The positional arguments are the unmodified
workbooks linked in CMC4-notes.md, in PMID order 22984289, 29568061, 34800366.
Coordinates are one-based Excel rows and columns. Tab-delimited output keeps the
published headings and cell values together. Each workbook hash pins the version.
"""

import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd


def verified_path(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected workbook version: {path}")
    return path


def emit(pmid, sheet, rows, columns, heading, data):
    print(f"PMID:{pmid}\t{sheet}\trows {rows}\tcolumns {columns}")
    for cells in (heading, data):
        print(
            "\t".join(("" if value is None else str(value).strip()) for value in cells)
        )


def xlsx_excerpt(book, pmid, sheet, header_row, data_row, columns):
    letters = [openpyxl.utils.get_column_letter(n) for n in columns]
    selected = []
    for n, row in enumerate(book[sheet].values, 1):
        if n in (header_row, data_row):
            selected.append([row[col - 1] for col in columns])
        if n == data_row:
            break
    header, record = selected
    emit(pmid, sheet, f"{header_row},{data_row}", ",".join(letters), header, record)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("yeast", type=Path)
    parser.add_argument("bioid", type=Path)
    parser.add_argument("mitocop", type=Path)
    args = parser.parse_args()

    book = xlrd.open_workbook(
        verified_path(
            args.yeast,
            "1e43ba839933efb04a86e7057e7ec17eecbdf5f57729c3357297c1dcdfd145c3",
        )
    )
    sheet = book.sheet_by_name("REFERENCE")
    emit(
        22984289,
        sheet.name,
        "2,10",
        "A,B,C,D,E",
        sheet.row_values(1)[:5],
        sheet.row_values(9)[:5],
    )
    book.release_resources()

    bioid = openpyxl.load_workbook(
        verified_path(
            args.bioid,
            "9b8c1fe286c7e73ae0230556b9eec167ead8c4cba314063a6915185452518c58",
        ),
        read_only=True,
        data_only=True,
    )
    xlsx_excerpt(bioid, 29568061, "a", 6, 43, (1, 2, 5, 14))
    xlsx_excerpt(bioid, 29568061, "c", 6, 5890, (1, 2, 3, 4, 5, 13, 15))
    xlsx_excerpt(bioid, 29568061, "c", 6, 5890, (1, 3, 9, 10, 11, 12))
    bioid.close()

    mitocop = openpyxl.load_workbook(
        verified_path(
            args.mitocop,
            "10690847c50567e11055d474fbe265fe5d699384f38437acd95734f0a87a9183",
        ),
        read_only=True,
        data_only=True,
    )
    xlsx_excerpt(mitocop, 34800366, "(A) All protein groups", 1, 2, (32, 41, 76))
    xlsx_excerpt(mitocop, 34800366, "(A) All protein groups", 2, 215, (5, 32, 41, 76))
    xlsx_excerpt(mitocop, 34800366, "(B) MitoCoP (1,134 genes)", 2, 190, (1, 2, 3, 4))
    mitocop.close()


if __name__ == "__main__":
    main()
