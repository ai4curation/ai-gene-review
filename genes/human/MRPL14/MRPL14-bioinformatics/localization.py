"""Read the antibody, cell and compartment fields directly from the HPA XML record."""

import argparse
import xml.etree.ElementTree as ET

import requests

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("ensembl", nargs="?", default="ENSG00000180992")
ensembl = parser.parse_args().ensembl
url = f"https://www.proteinatlas.org/{ensembl}.xml"
response = requests.get(url, timeout=45)
response.raise_for_status()
entry = ET.fromstring(response.content).find("entry")
sub = entry.find("cellExpression")
for field in ("verification", "summary", "data/location"):
    for element in sub.findall(field):
        print(
            "HPA", entry.findtext("name"), field, element.attrib, element.text, sep="\t"
        )
for antibody in entry.findall("antibody"):
    for data in antibody.findall("cellExpression/subAssay/data"):
        print(
            "HPA",
            antibody.get("id"),
            data.findtext("cellLine"),
            ", ".join(loc.text for loc in data.findall("location"))
            or "no location listed",
            sep="\t",
        )
