"""Read human MRPL32 entries from the original MitoCarta3.0 and MitoCoP Table S1 workbooks."""

import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd
from openpyxl.utils import column_index_from_string

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("mitocarta", type=Path)
parser.add_argument("mitocop", type=Path)
args = parser.parse_args()
for path in (args.mitocarta, args.mitocop):
    print("workbook SHA-256", sha256(path.read_bytes()).hexdigest(), sep="\t")
sheet = xlrd.open_workbook(args.mitocarta).sheet_by_index(1)
for i in range(sheet.nrows):
    row = sheet.row_values(i)
    if row[2] == "MRPL32":
        print(
            "MitoCarta3.0",
            sheet.name,
            i + 1,
            row[2],
            row[15],
            row[7],
            row[6],
            row[24],
            sep="\t",
        )
book = openpyxl.load_workbook(args.mitocop, read_only=True, data_only=True)
for sheet in book.worksheets[1:3]:
    for n, row in enumerate(sheet.values, 1):
        if n == 2:
            headers = row
        if "Q9BYC8" in row[:10]:
            print("MitoCoP Table S1", sheet.title, n, *row[:5], sep="\t")
            if sheet == book.worksheets[1]:
                columns = [column_index_from_string(c) - 1 for c in ("BX", "CE", "CK")]
                measurements = [f"{headers[i]}={row[i]}" for i in columns]
                print("MitoCoP membrane extraction", sheet.title, n, row[0], row[2], *measurements, sep="\t")
