"""Collect the source mappings, primary bovine identification and human MRPS2 imaging data."""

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


human = get("https://rest.uniprot.org/uniprotkb/Q9Y399.json").json()
prefixes = {
    "InterPro:IPR001865",
    "InterPro:IPR005706",
    "InterPro:IPR018130",
    "UniProtKB-SubCell:SL-0173",
}
for mapping in ("interpro2go", "uniprotkb_sl2go"):
    text = get("https://current.geneontology.org/ontology/external2go/" + mapping).text
    for line in text.splitlines():
        prefix = line.split(" ", 1)[0]
        if prefix in prefixes:
            writer.writerow(["GO mapping", prefix, mapping, line])

for rule in ("ARBA00028608", "ARBA00088365"):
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
            writer.writerow(
                ["ARBA", rule, "Q9Y399 matches condition set " + str(index), " and ".join(matched)]
            )

atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000122140.xml").content)
for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
    score = assay.find("verification[@type='reliability']")
    if score is not None:
        writer.writerow(["HPA", "MRPS2", "gene-level ICC/IF reliability", score.text])
for antibody in atlas.findall(".//antibody"):
    for sample in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
        for location in sample.findall("location"):
            writer.writerow(["HPA", antibody.get("id"), sample.findtext("cellLine"), location.text])

bovine = get("https://rest.uniprot.org/uniprotkb/P82923.json").json()
for reference in bovine["references"]:
    pmid = reference["citation"].get("id")
    if pmid in {"11279123", "24799711"}:
        writer.writerow(
            [
                "UniProtKB",
                "P82923",
                f"Bos taurus MRPS2 / PMID:{pmid}",
                ", ".join(reference["referencePositions"]),
            ]
        )
