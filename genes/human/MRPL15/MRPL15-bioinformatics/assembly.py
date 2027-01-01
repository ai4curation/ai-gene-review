"""Extract experimental rationales mentioning uL15m and mL44 from published Supplementary Table 5."""

import argparse
from hashlib import sha256
from pathlib import Path

from openpyxl import load_workbook

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("workbook", type=Path)
path = parser.parse_args().workbook
print("PMID:38992089 Supplementary Tables 1–6", "sha256", sha256(path.read_bytes()).hexdigest(), sep="\t")
sheet = load_workbook(path, read_only=True, data_only=True)["Supp.Tab5"]
for row in sheet.iter_rows():
    for cell in row:
        value = cell.value
        if isinstance(value, str) and ("mL44 co-elutes uL15m" in value or "uL15m co-elutes with mL44" in value):
            print(sheet.title, cell.coordinate, " ".join(value.split()), sep="\t")
