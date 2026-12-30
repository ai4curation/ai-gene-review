"""Extract MRPS23 and fission yeast Rsm25 from three primary supplementary workbooks."""
import argparse
import hashlib
from pathlib import Path

import requests
import xlrd

TABLES = [
    ("castello", 22658674, "https://ars.els-cdn.com/content/image/1-s2.0-S0092867412005764-mmc1.xls?download=1", "HeLa mRNA interactome.txt", "ENSG00000181610", (0, 1, 2, 3, 4, 7)),
    ("baltz", 22681889, "https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1", "identified proteins", "Q9Y3D9", (0, 3, 4, 5)),
    ("matsuyama", 16823372, "https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fnbt1222/MediaObjects/41587_2006_BFnbt1222_MOESM9_ESM.xls", "nbt1222-S9", "SPBC16A3.04", (0, 2, 7)),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name, *_ in TABLES:
        parser.add_argument("--" + name, type=Path, help="Use a downloaded workbook")
    args = parser.parse_args()
    for name, pmid, url, sheet, identifier, columns in TABLES:
        path = getattr(args, name)
        if path:
            data = path.read_bytes()
        else:
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            data = response.content
        print(f"PMID:{pmid} workbook sha256 {hashlib.sha256(data).hexdigest()}")
        tab = xlrd.open_workbook(file_contents=data).sheet_by_name(sheet)
        matches = [i for i in range(tab.nrows) if identifier in tab.row_values(i)]
        if len(matches) != 1:
            raise ValueError(f"{identifier}: expected one row, found {matches}")
        i = matches[0]
        print(f"PMID:{pmid} {sheet} row {i+1}", *(str(tab.cell_value(i,j)).strip() for j in columns), sep="\t")


if __name__ == "__main__":
    main()
