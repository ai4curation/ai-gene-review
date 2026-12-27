"""Extract the human MRPS30 rows from Castello et al. Table S1 (PMID:22658674)."""
import argparse
from hashlib import sha256
from pathlib import Path

import xlrd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    path = parser.parse_args().workbook
    book = xlrd.open_workbook(str(path))
    print("PMID:22658674 Table S1 sha256", sha256(path.read_bytes()).hexdigest())
    for name in ("HeLa mRNA interactome.txt", "HeLa Whole cell lysate"):
        sheet = book.sheet_by_name(name)
        headers = sheet.row_values(0)
        [index] = [i for i in range(1, sheet.nrows)
                   if sheet.row_values(i)[:2] == ["ENSG00000112996", "MRPS30"]]
        fields = [f"{key}={value}" for key, value in zip(headers, sheet.row_values(index))]
        print("PMID:22658674 Table S1", name, f"row {index + 1}", *fields, sep="\t")


if __name__ == "__main__":
    main()
