# /// script
# requires-python = ">=3.10"
# dependencies = ["xlrd==2.0.2"]
# ///
"""Emit the four source columns from the MC4100 cytosol supplement for RsfS."""
import csv
import sys
from pathlib import Path
from urllib.request import urlopen

import xlrd


def main():
    donor = Path(__file__).resolve().parents[3] / "ECOLI/rsfS/rsfS-uniprot.txt"
    accessions = [accession for line in donor.read_text().splitlines() if line.startswith("AC   ")
                  for accession in line[5:].strip(";").split("; ")]
    if accessions[0] != "P0AAT6" or "P05848" not in accessions[1:]:
        raise ValueError("Expected P05848 as a secondary accession of reviewed E. coli RsfS")

    url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls"
    with urlopen(url, timeout=60) as response:
        sheet = xlrd.open_workbook(file_contents=response.read()).sheet_by_name("Sheet1")
    rows = [sheet.row_values(i)[:4] for i in range(sheet.nrows) if sheet.cell_value(i, 1) == "P05848"]
    if len(rows) != 1:
        raise ValueError(f"Expected one P05848 entry in Sheet1, found {len(rows)}")
    protein_id, accession, description, ions = rows[0]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("protein_id", "accession", "description", "observed_parent_ions"))
    writer.writerow((protein_id, accession, description, int(ions)))


if __name__ == "__main__":
    main()
