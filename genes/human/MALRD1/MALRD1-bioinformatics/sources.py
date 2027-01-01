"""Write compact MALRD1 evidence records to standard output."""
import csv
import sys
from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "record", "value"])
hpa = "https://www.proteinatlas.org/ENSG00000204740.xml"
entry = ElementTree.fromstring(get(hpa).content).find("entry")
for antibody in entry.findall("antibody"):
    for assay in antibody.findall('cellExpression[@technology="ICC/IF"]/subAssay'):
        image = assay.find("image")
        for data in assay.findall("data"):
            for location in data.findall("location"):
                record = " | ".join([antibody.get("id"), data.findtext("cellLine"),
                                     location.get("GOId"), assay.findtext("verification")])
                writer.writerow([hpa, record, image.get("description")])

base = "https://current.geneontology.org/ontology/external2go/"
for name, prefix, go_id in [
    ("interpro2go", "InterPro:IPR000998 ", "GO:0016020"),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0089 ", "GO:0030659"),
]:
    url = base + name
    line, = [text for text in get(url).text.splitlines()
             if text.startswith(prefix) and text.endswith(go_id)]
    writer.writerow([url, name, line])

record = get("https://rest.uniprot.org/uniprotkb/Q5VYJ5.json").json()
taxon = get("https://rest.uniprot.org/taxonomy/9606").json()
lineage = {str(node["taxonId"]) for node in taxon["lineage"]} | {"9606"}
domains = {xref["id"] for xref in record["uniProtKBCrossReferences"]}
arba = "https://rest.uniprot.org/arba/ARBA00026971"
for group in get(arba).json()["mainRule"]["conditionSets"]:
    values = []
    for condition in group["conditions"]:
        kind = condition["type"]
        if condition["isNegative"] or kind not in {"InterPro id", "PANTHER id", "FunFam id", "taxon"}:
            break
        allowed = lineage if kind == "taxon" else domains
        hits = [item["value"] for item in condition["conditionValues"]
                if str(item.get("cvId", item["value"])) in allowed]
        if not hits:
            break
        values.append(kind + " " + ", ".join(hits))
    else:
        writer.writerow([arba, "matching input condition set", " AND ".join(values)])
