"""Extract MRPL12's classifications in three named human experiments from RBPbase."""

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
        if "MRPL12" not in values or "ENSG00000262814" not in values:
            continue
        for name, value in zip(header, values):
            fields = str(name).split()
            if fields and fields[0] in {"Hs_HEK293-RIC", "Hs_HeLa-RIC", "Hs_R-Deep"}:
                print(
                    "RBPbase",
                    sheet.title,
                    f"row {index}",
                    "MRPL12",
                    "ENSG00000262814",
                    *fields,
                    value,
                    sep="\t",
                )
