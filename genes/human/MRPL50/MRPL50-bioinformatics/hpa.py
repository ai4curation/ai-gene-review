"""Extract the HPA localization and antibody-specific immunofluorescence records for human mL50."""

import xml.etree.ElementTree as ET

import requests

gene = "ENSG00000136897"
response = requests.get(f"https://www.proteinatlas.org/{gene}.xml", timeout=60)
response.raise_for_status()
entry = ET.fromstring(response.content).find("entry")
assert entry is not None and entry.findtext("name") == "MRPL50"
cell = entry.find("cellExpression")
print(
    "HPA",
    gene,
    "ICC/IF",
    cell.findtext("summary"),
    cell.findtext("verification"),
    sep="\t",
)
for antibody in entry.findall("antibody"):
    for sample in antibody.findall("./cellExpression/subAssay/data"):
        for location in sample.findall("location"):
            print(
                "HPA",
                gene,
                antibody.get("id"),
                sample.findtext("cellLine"),
                location.get("GOId"),
                location.text,
                sep="\t",
            )
