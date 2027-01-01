"""Read the independently measured mitochondrial inventory in PMID:35602934, Table S6."""

from io import BytesIO

import openpyxl
import requests


url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9118663.1/mmc7.xlsx"
response = requests.get(url, timeout=45)
response.raise_for_status()
sheet = openpyxl.load_workbook(BytesIO(response.content), read_only=True, data_only=True).active
rows = iter(sheet.values)
headers = next(rows)
fields = ("dictyBase ID", "Dicty Uniprot ID", "Discovery method", "Protein name", "D. purpureum homolog")
ident, = [(number, record) for number, values in enumerate(rows, 2)
          if (record := dict(zip(headers, values)))["Dicty Uniprot ID"] == "Q54YK4"]
number, record = ident
print("PMID:35602934", "Table S6", number, *(record[field] for field in fields), sep="\t")
