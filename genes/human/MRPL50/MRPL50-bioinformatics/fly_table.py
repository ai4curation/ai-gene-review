"""Read the mRpL50 orthology entry from Marygold et al., Table 2 (PMID:17927810)."""

from hashlib import sha256
from xml.etree import ElementTree

import requests

url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC2246290.1/PMC2246290.1.xml"
response = requests.get(url, timeout=45)
response.raise_for_status()
root = ElementTree.fromstring(response.content)
print("JATS", url, sha256(response.content).hexdigest(), sep="\t")
rows = []
for table in root.findall(".//table-wrap"):
    if table.findtext("label") != "Table 2":
        continue
    for tr in table.findall(".//tr"):
        values = [
            " ".join("".join(cell.itertext()).split()) for cell in tr.findall("td")
        ]
        if values and values[0] == "MRPL50":
            rows.append(values)
(row,) = rows
print("PMID:17927810", "Table 2", *row, sep="\t")
