"""Collect database evidence for MED13 localization, mappings and interaction annotations."""

import csv
import sys
from xml.etree import ElementTree

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

session = requests.Session()
session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=[429, 502, 503, 504])))
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "record", "field", "value", "context"])


def get(url):
    response = session.get(url, timeout=40)
    response.raise_for_status()
    return response


for table, key in [("interpro2go", "InterPro:IPR009401"), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0191")]:
    data = get("https://current.geneontology.org/ontology/external2go/" + table).text
    matches = [line for line in data.splitlines() if line.startswith(key + " ")]
    if not matches:
        raise ValueError(f"Missing source mapping for {key}")
    for line in matches:
        writer.writerow(["GO mapping", key, table, line, "MED13 mapping input"])

atlas = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000108510.xml").content)
for assay in atlas.findall(".//cellExpression[@technology='ICC/IF']"):
    score = assay.find("verification[@type='reliability']")
    if score is not None:
        writer.writerow(["HPA", "MED13", "gene-level ICC/IF reliability", score.text, "all compartments"])
for antibody in atlas.findall(".//antibody"):
    for sample in antibody.findall("cellExpression/subAssay[@subtype='human cell lines']/data"):
        for location in sample.findall("location"):
            writer.writerow(["HPA", "MED13", antibody.get("id"), sample.findtext("cellLine"), location.text])

for acc in ["Q9UHV7", "Q5SWW4"]:
    record = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json").json()
    for xref in record["uniProtKBCrossReferences"]:
        if xref["database"] in {"PANTHER", "MGI", "InterPro", "HGNC"}:
            writer.writerow(["UniProt", acc, xref["database"], xref["id"], record["organism"]["scientificName"]])

base = "https://reactome.org/ContentService/data/"
for event in ["R-HSA-212352", "R-HSA-212380", "R-HSA-212432", "R-HSA-9836857", "R-HSA-9843120"]:
    record = get(base + "query/" + event).json()
    refs = get(f"{base}participants/{event}/referenceEntities").json()
    matches = [entry["displayName"] for entry in refs if entry.get("identifier") == "Q9UHV7"]
    compartment = "|".join(entry["displayName"] for entry in record["compartment"])
    writer.writerow(["Reactome", event, record["displayName"], compartment, "|".join(matches) or "no matching participant"])

interaction_url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
ids = {"12421765", "25281560", "33961781"}
results = {}
page = 0
while True:
    response = session.post(interaction_url, params={"query": "Q9UHV7", "page": page, "pageSize": 100, "draw": 1}, timeout=40)
    response.raise_for_status()
    listing = response.json()
    for item in listing["data"]:
        pmid = str(item["publicationPubmedIdentifier"])
        if item["negative"] or pmid not in ids:
            continue
        pair = sorted([item["uniqueIdA"].split("-")[0], item["uniqueIdB"].split("-")[0]])
        if pair == ["Q9UHV7", "Q9ULK4"]:
            results[(pmid, item["ac"])] = item
    page += 1
    if page * 100 >= listing["recordsFiltered"]:
        break
    if not listing["data"]:
        raise RuntimeError("Incomplete IntAct result for Q9UHV7")
for pmid in sorted(ids):
    hits = [(key, item) for key, item in sorted(results.items()) if key[0] == pmid]
    if not hits:
        writer.writerow(["IntAct", pmid, "Q9UHV7 / Q9ULK4", "no matched record", "positive interactions only"])
    for (_, ac), item in hits:
        context = f"{ac} / {item['detectionMethod']} / {item['expansionMethod'] or 'not expanded'} / host {item['hostOrganismTaxId']}"
        writer.writerow(["IntAct", pmid, "Q9UHV7 / Q9ULK4", f"{item['uniqueIdA']} / {item['uniqueIdB']}", context])
