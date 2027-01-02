"""Extract LANCL2 location evidence and the InterPro and UniProt GO mappings."""
from pathlib import Path
import xml.etree.ElementTree as ET
import requests

def fetch(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r

for source, ids in [
    ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0191 ", "UniProtKB-SubCell:SL-0086 ", "UniProtKB-SubCell:SL-0039 ")),
    ("interpro2go", ("InterPro:IPR012341 ", "InterPro:IPR007822 ")),
]:
    text = fetch("https://current.geneontology.org/ontology/external2go/" + source).text
    for line in text.splitlines():
        if line.startswith(ids):
            print(line)

entry = ET.fromstring(fetch("https://www.proteinatlas.org/ENSG00000132434.xml").content).find("entry")
icc = entry.find("cellExpression[@technology='ICC/IF']")
print(" | ".join(["HPA", entry.findtext("name"), icc.findtext("verification"), icc.findtext("summary")]))
for ab in entry.findall("antibody"):
    sa = ab.find("cellExpression[@technology='ICC/IF']/subAssay")
    if sa is not None:
        for data in sa.findall("data"):
            locations = [loc.text for loc in data.findall("location")]
            if locations:
                print(" | ".join(["HPA", ab.get("id"), sa.findtext("verification"), data.findtext("cellLine"), ", ".join(locations)]))
