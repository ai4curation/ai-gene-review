"""Print source records for KIDINS220 localization annotations.

Run beside KIDINS220-uniprot.txt or invoke from any directory; Reactome
component paths stop at the entity with the KIDINS220 accession.
"""
from functools import lru_cache
from pathlib import Path
import xml.etree.ElementTree as ET

import requests

record = (Path(__file__).resolve().parent.parent / "KIDINS220-uniprot.txt").read_text()
def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response

mapping = fetch("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go").text
for line in mapping.splitlines():
    if line.startswith(("UniProtKB-SubCell:SL-0152 ", "UniProtKB-SubCell:SL-0162 ")):
        print(line)
rule = fetch("https://rest.uniprot.org/arba/ARBA00029243.json").json()["mainRule"]
for group in rule["conditionSets"]:
    tests = []
    for condition in group["conditions"]:
        values = [v["value"] for v in condition["conditionValues"]]
        present = any(value in record for value in values)
        if present == condition["isNegative"]:
            break
        tests.append(f"{condition['type']}={' or '.join(values)}")
    else:
        print("ARBA00029243 | matched inputs | " + " AND ".join(tests))

entry = ET.fromstring(fetch("https://www.proteinatlas.org/ENSG00000134313.xml").content)
overview = entry.find('.//cellExpression[@technology="ICC/IF"]')
print("HPA | KIDINS220 | " + overview.findtext("verification") + " | " + overview.findtext("summary"))
for antibody in entry.findall(".//antibody[@id]"):
    for sub in antibody.findall('.//cellExpression[@technology="ICC/IF"]/subAssay'):
        for sample in sub.findall("data"):
            locations = [v.text for v in sample.findall("location")]
            if locations:
                print(" | ".join(["HPA", antibody.get("id"), sub.findtext("verification"), sample.findtext("cellLine"), ", ".join(locations)]))

@lru_cache(maxsize=None)
def get_entity(ident):
    return fetch(f"https://reactome.org/ContentService/data/query/{ident}").json()

def participant_paths(entity, prefix=()):
    label = entity.get("stId", str(entity["dbId"])) + " " + entity["displayName"]
    path = (*prefix, label)
    if entity["schemaClass"] == "EntityWithAccessionedSequence":
        if entity.get("referenceEntity", {}).get("identifier") == "Q9ULH0":
            yield path
        return
    for field in ("input", "output", "catalystActivity", "physicalEntity", "hasComponent", "hasMember"):
        children = entity.get(field, [])
        for child in ([children] if isinstance(children, dict) else children):
            if isinstance(child, dict) and "dbId" in child:
                yield from participant_paths(get_entity(child["dbId"]), path)
for reaction in ("R-HSA-169895", "R-HSA-169904", "R-HSA-169905"):
    for path in sorted(set(participant_paths(get_entity(reaction)))):
        print(" | ".join(path))
