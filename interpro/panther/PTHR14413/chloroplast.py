"""Extract the Arabidopsis bL17 locus from the original chloroplast proteome workbooks."""

from hashlib import sha256

import requests
import xlrd

base = "https://pmc-oa-opendata.s3.amazonaws.com/PMC2291561.1/pone.0001994."
for supplement, title, columns in [
    ("s002", "S1 chloroplast proteins", (1, 3, 8, 10)),
    ("s003", "S2 stroma-enriched proteins", (1, 2, 3, 4)),
]:
    response = requests.get(base + supplement + ".xls", timeout=60)
    response.raise_for_status()
    print("SHA-256", supplement, sha256(response.content).hexdigest(), sep="\t")
    workbook = xlrd.open_workbook(file_contents=response.content)
    matches = []
    for sheet in workbook.sheets():
        for index in range(sheet.nrows):
            row = sheet.row_values(index)
            if len(row) > 1 and str(row[1]).upper() == "AT3G54210.1":
                matches.append((sheet.name, index + 1, *(row[col] for col in columns)))
    assert len(matches) == 1, (supplement, matches)
    print("PMID:18431481", title, *matches[0], sep="\t")
