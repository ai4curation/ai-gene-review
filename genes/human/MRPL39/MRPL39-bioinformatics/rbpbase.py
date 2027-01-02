"""Extract MRPL39's classifications in the HeLa RNA interactome from RBPbase."""

from hashlib import sha256
from io import BytesIO

import openpyxl
import requests

url = "https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx"
response = requests.get(url, timeout=60)
response.raise_for_status()
print(
    "RBPbase human", "workbook SHA-256", sha256(response.content).hexdigest(), sep="\t"
)
book = openpyxl.load_workbook(BytesIO(response.content), read_only=True, data_only=True)
for sheet in book:
    sheet.reset_dimensions()
    rows = sheet.values
    header = next(rows)
    for index, values in enumerate(rows, 2):
        if "MRPL39" not in values or "ENSG00000154719" not in values:
            continue
        for name, value in zip(header, values):
            fields = str(name).split()
            if fields and fields[0] in {"Hs_HeLa-RIC"}:
                print(
                    "RBPbase",
                    sheet.title,
                    f"row {index}",
                    "MRPL39",
                    "ENSG00000154719",
                    *fields,
                    value,
                    sep="\t",
                )
