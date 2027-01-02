"""Collect the source mappings, HPA ICC/IF observations and Reactome event for human MTPAP."""

import csv
import sys
from xml.etree import ElementTree

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1,
                                                       status_forcelist=[429, 502, 503, 504])))
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "accession", "field", "value"])


def get(url):
    result = session.get(url, timeout=45)
    result.raise_for_status()
    return result


for table, prefix in [
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0086 "),
    ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 "),
    ("ec2go", "EC:2.7.7.19 "),
]:
    text = get("https://current.geneontology.org/ontology/external2go/" + table).text
    matches = [line for line in text.splitlines() if line.startswith(prefix)]
    if not matches:
        raise ValueError(f"Missing mapping for {prefix}")
    for line in matches:
        writer.writerow(["GO external2go", prefix.strip(), table, line])

go = get("https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:1990817/complete").json()["results"][0]
for xref in go["xRefs"]:
    if xref["dbCode"].upper() in {"RHEA", "EC"}:
        writer.writerow(["QuickGO", "GO:1990817", xref["dbCode"], xref["dbId"]])

atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000107951.xml").content)
for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
    score = assay.find("verification[@type='reliability']")
    if score is not None:
        writer.writerow(["HPA", "MTPAP", "gene-level ICC/IF reliability", score.text])
for antibody in atlas.findall(".//antibody"):
    for sample in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
        for location in sample.findall("location"):
            writer.writerow(["HPA", antibody.get("id"), sample.findtext("cellLine"), location.text])

react = "https://reactome.org/ContentService/data/"
event = "R-HSA-9936998"
record = get(react + "query/" + event).json()
for catalyst in record["catalystActivity"]:
    writer.writerow(["Reactome", event, "catalyst", catalyst["displayName"]])
for compartment in record["compartment"]:
    writer.writerow(["Reactome", event, "compartment", compartment["displayName"]])

# Preserve the matched input as provenance. The rule's output is not evidence.
arba = "ARBA00026705"
rule = get(f"https://rest.uniprot.org/arba/{arba}.json").json()
protein = get("https://rest.uniprot.org/uniprotkb/Q9NVV4.json").json()
identifiers = {
    "InterPro id": {x["id"] for x in protein["uniProtKBCrossReferences"] if x["database"] == "InterPro"},
    "PANTHER id": {x["id"].split(":")[0] for x in protein["uniProtKBCrossReferences"] if x["database"] == "PANTHER"},
    "taxon": set(protein["organism"]["lineage"]),
}
for group in rule["mainRule"]["conditionSets"]:
    constraints = group["conditions"]
    if all(not c["isNegative"] and c["type"] in identifiers and any(
        v["value"] in identifiers[c["type"]] for v in c["conditionValues"]
    ) for c in constraints):
        matched = [v["value"] for c in constraints for v in c["conditionValues"] if v["value"] in identifiers[c["type"]]]
        writer.writerow(["UniRule", arba, "matched Q9NVV4 conditions", " + ".join(matched)])

wanted = {
    ("21903422", "Q13137"), ("21903422", "Q9QYP6"), ("21903422", "Q9UHD2"),
    ("33961781", "Q13137"),
}
page = 0
found = {}
while True:
    response = session.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": "Q9NVV4", "page": page, "pageSize": 100, "draw": 1}, timeout=40
    )
    response.raise_for_status()
    listing = response.json()
    for entry in listing["data"]:
        if entry["negative"]:
            continue
        pmid = str(entry["publicationPubmedIdentifier"])
        pair = {entry[key].split("-")[0] for key in ("uniqueIdA", "uniqueIdB")}
        for ref, partner in wanted:
            if pmid == ref and pair == {"Q9NVV4", partner}:
                found[pmid, partner, entry["ac"]] = entry["detectionMethod"]
    page += 1
    if page * 100 >= listing["recordsFiltered"]:
        break
    if not listing["data"]:
        raise RuntimeError("Incomplete IntAct record list")
for pmid, partner in sorted(wanted):
    hits = [(ac, method) for (ref, other, ac), method in sorted(found.items())
            if pmid == ref and other == partner]
    for ac, method in hits:
        writer.writerow(["IntAct", f"PMID:{pmid}", f"Q9NVV4 / {partner}", f"{ac} / {method}"])
