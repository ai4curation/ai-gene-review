"""Look up MRPL15 in the RBPbase human workbook by gene and study identifier."""

import argparse
from hashlib import sha256
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.utils import get_column_letter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    workbook = parser.parse_args().workbook
    print("RBPbase human workbook", "sha256", sha256(workbook.read_bytes()).hexdigest(), sep="\t")
    sheet = load_workbook(workbook, read_only=True, data_only=True).active
    sheet.reset_dimensions()
    rows = iter(sheet.values)
    headings = next(rows)
    studies = {"RBPBASE000000007.1", "RBPBASE000000009.1"}
    columns = {
        i: heading.splitlines()
        for i, heading in enumerate(headings)
        if isinstance(heading, str) and heading.splitlines()[-1] in studies
    }
    assert len(columns) == len(studies)
    for row_number, row in enumerate(rows, 2):
        if row[0] == "MRPL15" and row[1] == "ENSG00000137547":
            for i, (assay, study) in columns.items():
                cell = f"{get_column_letter(i + 1)}{row_number}"
                print(study, assay, row[0], row[1], cell, row[i], sep="\t")
            return
    raise ValueError("MRPL15 with Ensembl ID ENSG00000137547 was absent")


if __name__ == "__main__":
    main()
