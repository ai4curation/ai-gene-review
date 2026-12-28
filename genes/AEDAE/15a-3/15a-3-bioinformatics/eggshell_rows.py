"""Extract the Q16G12 entries from Marinotti et al., Additional file 1.

Usage: python eggshell_rows.py 1471-213X-14-15-S1.xls > eggshell_rows.tsv
See RESULTS.md for the input, output fields and interpretation.
"""

import csv
import hashlib
from pathlib import Path
import sys

import xlrd


def main(workbook_path: Path) -> None:
    expected = "6aec432f8d96869907b21b59f05561d5b3a4943916fc92dfb4d036d69c41d828"
    data = workbook_path.read_bytes()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError("Workbook differs from Marinotti et al., Additional file 1")
    sheet = xlrd.open_workbook(file_contents=data).sheet_by_name("Sheet1 - Table 1")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["Excel row", "Gel slice", "Accession", "Description"])
    gel_slice = ""
    for row in range(sheet.nrows):
        heading, accession, description = sheet.row_values(row, 0, 3)
        if str(heading).startswith("Gel slice "):
            gel_slice = heading.removeprefix("Gel slice ")
        if accession == "Q16G12":
            writer.writerow([row + 1, gel_slice, accession, description])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
