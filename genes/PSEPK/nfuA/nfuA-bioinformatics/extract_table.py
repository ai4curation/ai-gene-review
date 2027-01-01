"""Extract the NfuA record and control measurements from Weimer et al., Table S1."""
import csv
import sys
from pathlib import Path

import openpyxl

workbook = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
try:
    rows = workbook["Add. File_2_Tab1"].values
    header = next(row for row in rows if "Accession" in row)
    fields = ["Gene Name", "PP_Number", "Accession", "Protein name", "LFQ(log2)_CTRL_01",
              "LFQ(log2)_CTRL_02", "LFQ(log2)_CTRL_03"]
    indices = [header.index(field) for field in fields]
    match, = (row for row in rows if row[header.index("Accession")] == "Q88KB2")
    with Path(__file__).with_name("Weimer-Table-S1.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerows((fields, [match[i] for i in indices]))
finally:
    workbook.close()
