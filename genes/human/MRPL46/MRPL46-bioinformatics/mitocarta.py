"""Look up this human gene in the original MitoCarta3.0 inventory workbook."""

import argparse
from hashlib import sha256
from pathlib import Path

import xlrd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    path = parser.parse_args().workbook
    gene = Path(__file__).resolve().parents[1].name
    sheet = xlrd.open_workbook(path).sheet_by_name("A Human MitoCarta3.0")
    headers = sheet.row_values(0)
    indices = [
        headers.index(key)
        for key in (
            "Symbol",
            "UniProt",
            "MitoCarta3.0_SubMitoLocalization",
            "MitoCarta3.0_Evidence",
        )
    ]
    rows = [
        (i + 1, sheet.row_values(i))
        for i in range(1, sheet.nrows)
        if sheet.cell_value(i, indices[0]) == gene
    ]
    ((number, row),) = rows
    print(
        "PMID:33174596 workbook",
        "sha256",
        sha256(path.read_bytes()).hexdigest(),
        sep="\t",
    )
    print(sheet.name, f"row {number}", *(row[i] for i in indices), sep="\t")


if __name__ == "__main__":
    main()
