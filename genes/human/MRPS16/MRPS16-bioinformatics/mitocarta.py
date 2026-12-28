"""Report MRPS16's entry from the human MitoCarta3.0 workbook."""
import argparse
from hashlib import sha256
from pathlib import Path

import xlrd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    path = parser.parse_args().workbook
    sheet = xlrd.open_workbook(str(path)).sheet_by_name("A Human MitoCarta3.0")
    headers = sheet.row_values(0)
    index = headers.index("UniProt")
    [row_number] = [i for i in range(1, sheet.nrows) if sheet.cell_value(i, index) == "Q9Y3D3"]
    row = dict(zip(headers, sheet.row_values(row_number)))
    print("Human MitoCarta3.0 workbook sha256", sha256(path.read_bytes()).hexdigest())
    print(sheet.name, f"row {row_number + 1}", row["Symbol"], row["UniProt"],
          row["MitoCarta3.0_SubMitoLocalization"], row["MitoCarta3.0_Evidence"], sep="\t")


if __name__ == "__main__":
    main()
