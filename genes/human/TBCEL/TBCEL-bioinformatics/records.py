"""Print the mapped location, microscopy record and PAINT gains used in the TBCEL review.

Run from the repository root with the PAINT 19.0 archive unpacked under .cache/paint.
"""
import xml.etree.ElementTree as ET
from pathlib import Path

import requests


def fetch(url):
    result = requests.get(url, timeout=45)
    result.raise_for_status()
    return result


mapping = fetch("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go")
for line in mapping.text.splitlines():
    if line.startswith("UniProtKB-SubCell:SL-0090 "):
        print(line)
record = ET.fromstring(fetch("https://www.proteinatlas.org/ENSG00000154114.xml").content)
entry = record.find("entry")
icc = entry.find("cellExpression[@technology='ICC/IF']")
print(" | ".join(["HPA", entry.findtext("name"), icc.findtext("verification"), " ".join(icc.findtext("summary").split())]))
for antibody in entry.findall("antibody"):
    assay = antibody.find("cellExpression[@technology='ICC/IF']/subAssay")
    if assay is None:
        continue
    for data in assay.findall("data"):
        locations = [loc.text for loc in data.findall("location")]
        if locations:
            print(" | ".join(["HPA", antibody.get("id"), assay.findtext("verification"), data.findtext("cellLine"), ", ".join(locations)]))
terms = {"GO:0000226", "GO:0043014", "GO:0005737", "GO:0007023"}
gaf = Path(".cache/paint/paint-19.0-2026-08-28/IBD.gaf")
for line in gaf.read_text().splitlines():
    fields = line.split("\t")
    if len(fields) >= 15 and fields[1] == "PTN001031924" and fields[4] in terms:
        print(" | ".join(["PAINT 19.0", fields[1], fields[4], fields[6], fields[7], fields[13]]))
