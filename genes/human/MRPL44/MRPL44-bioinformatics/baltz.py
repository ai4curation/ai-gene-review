"""Extract the MRPL44 identification from Baltz et al. supplementary Table S1."""

import argparse
from hashlib import sha256
from pathlib import Path

import xlrd


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbook", type=Path)
path = parser.parse_args().workbook
print("PMID:22681889 Table S1", "sha256", sha256(path.read_bytes()).hexdigest(), sep="\t")
sheet = xlrd.open_workbook(path).sheet_by_name("identified proteins")
for index in range(sheet.nrows):
    row = sheet.row_values(index)
    if row[4] == "MRPL44":
        print(sheet.name, "row " + str(index + 1), *[str(cell).strip() for cell in row[1:6]], sep="\t")
