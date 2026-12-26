"""Read HPA localization and extract human MRPS26 from MitoCoP and MitoCarta3.0."""
import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl
import requests
import xlrd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mitocop", type=Path, required=True)
    parser.add_argument("--mitocarta", type=Path, required=True)
    args = parser.parse_args()
    response = requests.get("https://www.proteinatlas.org/ENSG00000125901.json", timeout=45)
    response.raise_for_status()
    record = response.json()
    assert record["Gene"] == "MRPS26" and record["Ensembl"] == "ENSG00000125901"
    print("Human Protein Atlas", record["Gene"], record["Ensembl"],
          "main location " + ", ".join(record["Subcellular main location"]),
          "Reliability (IF) " + record["Reliability (IF)"], sep="\t")
    print("MitoCoP workbook sha256", sha256(args.mitocop.read_bytes()).hexdigest())
    book = openpyxl.load_workbook(args.mitocop, read_only=True, data_only=True)
    [(i, row)] = [(i, row) for i, row in enumerate(book.worksheets[1].values, 1) if row[4] == "Q9BYN8"]
    print("PMID:34800366 Table S1", book.worksheets[1].title, f"row {i}", f"group {row[0]}",
          f"accessions {row[2]}", f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    [(i, row)] = [(i, row) for i, row in enumerate(book.worksheets[2].values, 1) if row[1:3] == ("Q9BYN8", "MRPS26")]
    print("PMID:34800366 Table S1", book.worksheets[2].title, f"row {i}", f"group {row[0]}", row[1], row[2], sep="\t")
    print("MitoCarta3.0 workbook sha256", sha256(args.mitocarta.read_bytes()).hexdigest())
    sheet = xlrd.open_workbook(str(args.mitocarta)).sheet_by_name("A Human MitoCarta3.0")
    headers = sheet.row_values(0)
    [(i, row)] = [(i + 1, dict(zip(headers, sheet.row_values(i)))) for i in range(1, sheet.nrows)
                  if sheet.cell_value(i, headers.index("UniProt")) == "Q9BYN8"]
    print("MitoCarta3.0", sheet.name, f"row {i}", row["Symbol"], row["UniProt"],
          row["MitoCarta3.0_SubMitoLocalization"], row["MitoCarta3.0_Evidence"], sep="\t")


if __name__ == "__main__":
    main()
