"""Extract MRPL23 from Morgenstern et al. Table S1, with workbook provenance."""

import argparse
from hashlib import sha256
from pathlib import Path
import openpyxl

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("workbook", type=Path)
path = p.parse_args().workbook
print("PMID:34800366 Table S1 sha256", sha256(path.read_bytes()).hexdigest(), sep="\t")
book = openpyxl.load_workbook(path, read_only=True, data_only=True)
for sheet in book.worksheets[1:3]:
    for i, row in enumerate(sheet.values, 1):
        if sheet == book.worksheets[1] and row[12] == "MRPL23":
            print(
                "PMID:34800366 Table S1",
                sheet.title,
                f"row {i}",
                "MRPL23",
                f"group {row[0]}",
                f"identified={row[1]}",
                row[2],
                f"representative {row[4]}",
                sep="\t",
            )
        if sheet == book.worksheets[2] and row[2] == "MRPL23":
            print(
                "PMID:34800366 Table S1",
                sheet.title,
                f"row {i}",
                row[2],
                row[0],
                row[1],
                sep="\t",
            )
