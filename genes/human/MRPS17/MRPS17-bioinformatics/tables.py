"""Extract the uS17m rows of three primary workbooks. Requires openpyxl and xlrd."""
import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd


def mitocop(path):
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    [(i, row)] = [(i, row) for i, row in enumerate(book.worksheets[1].values, 1) if row[4] == "Q9Y2R5"]
    print("PMID:34800366 Table S1", book.worksheets[1].title, f"row {i}", f"group {row[0]}",
          f"accessions {len(row[2].split(';'))}", f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    [(i, row)] = [(i, row) for i, row in enumerate(book.worksheets[2].values, 1) if row[1:3] == ("Q9Y2R5", "MRPS17")]
    print("PMID:34800366 Table S1", book.worksheets[2].title, f"row {i}", f"group {row[0]}", row[1], row[2], sep="\t")


def fly(path):
    sheet = xlrd.open_workbook(str(path)).sheet_by_name("Human_mito_sub_location")
    [(i, row)] = [(i + 1, sheet.row_values(i)) for i in range(sheet.nrows) if sheet.cell_value(i, 1) == "MRPS17"]
    print("PMID:26362788 Dataset S2", sheet.name, f"row {i}", row[1], row[7], row[6].strip(","),
          f"RepA/Ctrl {row[8]}", f"RepB/Ctrl {row[9]}", f"fly labeling {row[10]}", sep="\t")


def mitocarta(path):
    sheet = xlrd.open_workbook(str(path)).sheet_by_name("A Human MitoCarta3.0")
    headers = sheet.row_values(0)
    [(i, row)] = [(i + 1, dict(zip(headers, sheet.row_values(i)))) for i in range(1, sheet.nrows)
                  if sheet.cell_value(i, headers.index("UniProt")) == "Q9Y2R5"]
    print("MitoCarta3.0", sheet.name, f"row {i}", row["Symbol"], row["UniProt"],
          row["MitoCarta3.0_SubMitoLocalization"], row["MitoCarta3.0_Evidence"], sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for option in ("mitocop", "fly", "mitocarta"):
        parser.add_argument("--" + option, type=Path, required=True)
    args = parser.parse_args()
    for name, extract in (("mitocop", mitocop), ("fly", fly), ("mitocarta", mitocarta)):
        path = getattr(args, name)
        print(name, "workbook sha256", sha256(path.read_bytes()).hexdigest())
        extract(path)
