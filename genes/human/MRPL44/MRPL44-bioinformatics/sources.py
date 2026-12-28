"""Collect the source mappings, mouse homology and human MRPL44 imaging data."""

import csv
import sys
from xml.etree import ElementTree

import requests

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "identifier", "field", "value"])


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


human = get("https://rest.uniprot.org/uniprotkb/Q9H9J2.json").json()
prefixes = {"InterPro:IPR044444", "InterPro:IPR036389", "UniProtKB-SubCell:SL-0170", "UniProtKB-SubCell:SL-0173"}
for mapping in ("interpro2go", "uniprotkb_sl2go"):
    text = get("https://current.geneontology.org/ontology/external2go/" + mapping).text
    for line in text.splitlines():
        prefix = line.split(" ", 1)[0]
        if prefix in prefixes:
            writer.writerow(["GO mapping", prefix, mapping, line])

for rule in ("ARBA00088366",):
    data = get("https://rest.uniprot.org/arba/" + rule + ".json").json()
    by_type = {"taxon": set(human["organism"]["lineage"]) | {"Homo sapiens"}}
    for record in human["uniProtKBCrossReferences"]:
        by_type.setdefault(record["database"] + " id", set()).add(record["id"])
    for index, group in enumerate(data["mainRule"]["conditionSets"], 1):
        matched = []
        for condition in group["conditions"]:
            values = {item["value"] for item in condition["conditionValues"]}
            hits = values & by_type.get(condition["type"], set())
            if bool(hits) == condition.get("isNegative", False):
                break
            matched.append(condition["type"] + " " + ", ".join(sorted(hits or values)))
        else:
            writer.writerow(["ARBA", rule, "Q9H9J2 matches condition set " + str(index), " and ".join(matched)])

atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000135900.xml").content)
for chain in atlas.findall(".//chain[@gene='MRPL44']"):
    for ab in chain.findall("antibody[@start_position]"):
        span = f"{ab.get('start_position')}..{ab.get('end_position')}"
        writer.writerow(["HPA", ab.get("name"), chain.get("ensembl_peptide_id") + " antigen range", span])

for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
    score = assay.find("verification[@type='reliability']")
    if score is not None:
        writer.writerow(["HPA", "MRPL44", "gene-level ICC/IF reliability", score.text])
for antibody in atlas.findall(".//antibody"):
    for sample in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
        for location in sample.findall("location"):
            writer.writerow(["HPA", antibody.get("id"), sample.findtext("cellLine"), location.text])

mouse = get("https://rest.uniprot.org/uniprotkb/Q9CY73.json").json()
for comment in mouse["comments"]:
    if comment["commentType"] == "SUBCELLULAR LOCATION":
        for loc in comment.get("subcellularLocations", []):
            item = loc["location"]
            sources = ",".join(e.get("source", "") + ":" + e.get("id", "") for e in item.get("evidences", []))
            writer.writerow(["UniProtKB", "Q9CY73", "mouse location", item["value"] + " " + sources])
for record in mouse["uniProtKBCrossReferences"]:
    if record["database"] == "Ensembl" and any("ENSMUSP00000027464" in str(prop) for prop in record.get("properties", [])):
        writer.writerow(["Ensembl", record["id"], "mouse Mrpl44 / Q9CY73", "ENSMUSP00000027464"])
