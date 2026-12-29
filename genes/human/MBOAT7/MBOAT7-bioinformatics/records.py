"""Extract the source records cited in the MBOAT7 annotation review."""
import csv
from pathlib import Path
import xml.etree.ElementTree as ET

from requests import Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

UNIPROT = "https://rest.uniprot.org"
HPA = "https://www.proteinatlas.org/ENSG00000125505.xml"
RHEA2GO = "https://current.geneontology.org/ontology/external2go/rhea2go"
UPA2GO = "https://ftp.ebi.ac.uk/pub/databases/GO/goa/external2go/unipathway2go"
INTACT = ("https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/"
          "current/search/query/Q96N66?format=tab25")
REACTOME = "https://reactome.org/ContentService/data/query"


session = Session()
session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1,
                                                        status_forcelist=(429, 502, 503, 504))))

def get(url):
    response = session.get(url, timeout=30)
    response.raise_for_status()
    return response


def records():
    for url, key in [(RHEA2GO, "RHEA:35999"), (UPA2GO, "UniPathway:UPA00085")]:
        for line in get(url).text.splitlines():
            if line.startswith(key + " "):
                yield key, line, url

    url = f"{UNIPROT}/locations/SL-0097.json"
    location = get(url).json()
    for term in location["geneOntologies"]:
        yield location["id"], f"{location['name']} | {term['goId']} | {term['name']}", url

    gene_url = f"{UNIPROT}/uniprotkb/Q96N66.json"
    gene = get(gene_url).json()
    integrations = {r["id"] for r in gene["uniProtKBCrossReferences"]}
    for crossref in gene["uniProtKBCrossReferences"]:
        if crossref["database"] in ("InterPro", "PANTHER"):
            yield "Q96N66", f"{crossref['database']} | {crossref['id']} | {crossref['properties'][0]['value']}", gene_url

    rule_url = f"{UNIPROT}/arba/ARBA00027717.json"
    rule = get(rule_url).json()["mainRule"]
    lineage = set(gene["organism"]["lineage"])
    for group in rule["conditionSets"]:
        conditions = group["conditions"]
        if any(cond.get("isNegative") for cond in conditions):
            continue
        present = {"InterPro id": integrations, "PANTHER id": integrations, "taxon": lineage}
        if all(any(v["value"] in present.get(cond["type"], set()) for v in cond["conditionValues"])
               for cond in conditions):
            matched = [" or ".join(v["value"] for v in cond["conditionValues"]) for cond in conditions]
            yield "ARBA00027717", "Matched conditions on Q96N66: " + " AND ".join(matched), rule_url

    hpa = ET.fromstring(get(HPA).content)
    entry = hpa.find("entry")
    assay = entry.find("cellExpression")
    yield "HPA ICC/IF", f"{assay.findtext('summary')} Gene-level reliability: {assay.findtext('verification')}.", HPA
    for antibody in entry.findall("antibody"):
        for obs in antibody.findall('cellExpression/subAssay[@subtype="human cell lines"]/data'):
            for location in obs.findall(".//location"):
                yield antibody.get("id"), f"{obs.findtext('cellLine')} | {location.text}", HPA

    for line in get(INTACT).text.splitlines():
        fields = line.split("\t")
        if len(fields) >= 14 and "pubmed:21903422" in fields[8] and "uniprotkb:Q96N66" in fields[:2]:
            yield "IntAct", " | ".join([*fields[:2], fields[6], fields[8], fields[9], fields[10], fields[13]]), INTACT

    for event in ["R-HSA-1482598", "R-HSA-1482626"]:
        event_url = f"{REACTOME}/{event}"
        for assignment in get(event_url).json()["catalystActivity"]:
            catalyst_url = f"{REACTOME}/{assignment['dbId']}"
            catalyst = get(catalyst_url).json()
            activity = catalyst["activity"]
            yield event, f"{catalyst['physicalEntity']['displayName']} | {activity['displayName']} | GO:{activity['accession']}", catalyst_url


if __name__ == "__main__":
    rows = sorted(set(records()))
    if not rows:
        raise ValueError("No source records returned")
    with Path(__file__).with_name("records.tsv").open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
        writer.writerow(["record", "observation", "source"])
        writer.writerows(rows)
