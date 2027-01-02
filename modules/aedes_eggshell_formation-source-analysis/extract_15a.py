"""Extract the three 15a accessions from Marinotti et al., Additional file 1."""

import csv
import hashlib
from pathlib import Path
import sys

import xlrd


def main(workbook: Path) -> None:
    data = workbook.read_bytes()
    if hashlib.sha256(data).hexdigest() != "6aec432f8d96869907b21b59f05561d5b3a4943916fc92dfb4d036d69c41d828":
        raise ValueError("Expected the published Additional file 1")
    sheet = xlrd.open_workbook(file_contents=data).sheet_by_name("Sheet1 - Table 1")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["Excel row", "Gel slice", "Accession", "Description"])
    gel_slice = ""
    for row in range(sheet.nrows):
        heading, accession, description = sheet.row_values(row, 0, 3)
        if str(heading).startswith("Gel slice "):
            gel_slice = heading.removeprefix("Gel slice ")
        if accession in {"P19425", "Q16KE2", "Q16G12"}:
            writer.writerow([row + 1, gel_slice, accession, description])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
