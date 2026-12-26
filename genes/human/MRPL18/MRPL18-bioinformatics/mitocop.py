"""Read the original MitoCoP Table S1 workbook and identify human MRPL18."""

import argparse
from hashlib import sha256
from pathlib import Path

from openpyxl import load_workbook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    path = parser.parse_args().workbook
    print(
        "PMID:34800366 Table S1",
        "sha256",
        sha256(path.read_bytes()).hexdigest(),
        sep="\t",
    )
    wb = load_workbook(path, read_only=True, data_only=True)
    for sheet in wb.worksheets[1:3]:
        for i, row in enumerate(sheet.values, 1):
            if sheet == wb.worksheets[1] and row[12] == "MRPL18":
                print(
                    sheet.title,
                    f"row {i}",
                    "MRPL18",
                    f"group {row[0]}",
                    f"identified={row[1]}",
                    f"accessions={row[2]}",
                    f"majority={row[3]}",
                    sep="\t",
                )
            elif sheet == wb.worksheets[2] and row[2] == "MRPL18":
                print(
                    sheet.title,
                    f"row {i}",
                    "MRPL18",
                    f"group {row[0]}",
                    row[1],
                    sep="\t",
                )


if __name__ == "__main__":
    main()
