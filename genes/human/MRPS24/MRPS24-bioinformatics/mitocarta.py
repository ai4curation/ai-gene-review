"""Extract the MRPS24 evidence and submitochondrial assignment from human MitoCarta3.0."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path

import xlrd


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    raw = parser.parse_args().workbook.read_bytes()
    sheet = xlrd.open_workbook(file_contents=raw, on_demand=True).sheet_by_name("A Human MitoCarta3.0")
    headers = sheet.row_values(0)
    hits = []
    for i in range(1, sheet.nrows):
        row = dict(zip(headers, sheet.row_values(i)))
        if row["Symbol"] == "MRPS24" and row["UniProt"] == "Q96EL2":
            hits.append((i + 1, row))
    [(number, row)] = hits
    print("Human MitoCarta3.0 workbook sha256", sha256(raw).hexdigest())
    print(sheet.name, f"row {number}", row["Symbol"], row["UniProt"], row["MitoCarta3.0_SubMitoLocalization"],
          row["MitoCarta3.0_Evidence"], sep="\t")


if __name__ == "__main__":
    main()
