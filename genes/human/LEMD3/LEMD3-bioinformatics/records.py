"""Export the source mappings and immunofluorescence observations relevant to LEMD3."""
import csv
import sys
import xml.etree.ElementTree as ET

import requests

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")


def fetch(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


writer.writerow(["source", "record", "value"])
mappings = fetch("https://current.geneontology.org/ontology/external2go/interpro2go").text
for line in mappings.splitlines():
    if line.startswith("InterPro:IPR035979 "):
        writer.writerow(["InterPro2GO", "IPR035979", line])

base = "https://rest.uniprot.org"
location = fetch(f"{base}/locations/SL-0179.json").json()
for term in location["geneOntologies"]:
    writer.writerow(["UniProt location", location["id"], term["goId"] + " " + term["name"]])

rule = fetch(f"{base}/arba/ARBA00026328.json").json()["mainRule"]
protein = fetch(f"{base}/uniprotkb/Q9Y2U8.json").json()
interpro = {x["id"] for x in protein["uniProtKBCrossReferences"] if x["database"] == "InterPro"}
taxa = set(protein["organism"]["lineage"]) | {protein["organism"]["scientificName"]}
for conditions in rule["conditionSets"]:
    matched = []
    for condition in conditions["conditions"]:
        inputs = {"InterPro id": interpro, "taxon": taxa}.get(condition["type"], set())
        values = [x["value"] for x in condition["conditionValues"]]
        matches = sorted(set(values) & inputs)
        if condition["isNegative"] or not matches:
            break
        matched.append(", ".join(matches))
    else:
        writer.writerow(["ARBA matched inputs", "ARBA00026328", " AND ".join(matched)])

entry = ET.fromstring(fetch("https://www.proteinatlas.org/ENSG00000174106.xml").content).find("entry")
for assay in entry.findall("cellExpression"):
    grade = assay.findtext("verification")
    if grade:
        writer.writerow(["HPA gene", assay.get("technology"), grade])
for antibody in entry.findall("antibody"):
    for observation in antibody.findall("./cellExpression/subAssay/data"):
        cell = observation.findtext("cellLine")
        for location in observation.findall("location"):
            writer.writerow(["HPA " + antibody.get("id"), cell, location.text + " " + location.get("GOId", "")])
