"""Print the mapping inputs, imaging observations and Reactome records relevant to MED12 and MED12L."""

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
    response = session.get(url, timeout=45)
    response.raise_for_status()
    return response

for table, terms in [("interpro2go", ("InterPro:IPR019035", "InterPro:IPR021989")),
                     ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0191",))]:
    mapping = get("https://current.geneontology.org/ontology/external2go/" + table).text
    for term in terms:
        hits = [line for line in mapping.splitlines() if line.startswith(term + " ")]
        if not hits:
            raise ValueError(term)
        for line in hits:
            writer.writerow(["GO mapping", term, table, line, "source mapping"])

for gene, ensembl in [("MED12", "ENSG00000184634"), ("MED12L", "ENSG00000144893")]:
    root = ElementTree.fromstring(get(f"https://www.proteinatlas.org/{ensembl}.xml").content)
    for assay in root.findall(".//cellExpression[@technology='ICC/IF']"):
        reliability = assay.find("verification[@type='reliability']")
        if reliability is not None:
            writer.writerow(["HPA", gene, "gene-level ICC/IF reliability", reliability.text, "all compartments"])
    for antibody in root.findall(".//antibody"):
        for assay in antibody.findall("cellExpression/subAssay"):
            if assay.get("subtype") == "human cell lines":
                for sample in assay.findall("data"):
                    for location in sample.findall("location"):
                        writer.writerow(["HPA", gene, antibody.get("id"),
                                         sample.findtext("cellLine"), location.text])

for acc in ("A2AGH6", "A0A096MKF8"):
    record = get("https://rest.uniprot.org/uniprotkb/" + acc + ".json").json()
    for xref in record.get("uniProtKBCrossReferences", []):
        if xref["database"] in {"PANTHER", "InterPro", "RGD", "MGI", "Ensembl"}:
            writer.writerow(["UniProt", acc, xref["database"], xref["id"], record["organism"]["scientificName"]])
    for comment in record.get("comments", []):
        if comment["commentType"] in {"FUNCTION", "SUBUNIT"}:
            for paragraph in comment.get("texts", []):
                writer.writerow(["UniProt", acc, comment["commentType"], paragraph["value"],
                                 "|".join(x.get("id", "") for x in paragraph.get("evidences", []))])

for event in ["R-HSA-212352", "R-HSA-212380", "R-HSA-212432", "R-HSA-9836857", "R-HSA-9843120"]:
    url = "https://reactome.org/ContentService/data/"
    details = get(url + "query/" + event).json()
    refs = get(url + "participants/" + event + "/referenceEntities").json()
    hits = [entry["displayName"] for entry in refs if entry.get("identifier") == "Q93074"]
    compartment = "|".join(c["displayName"] for c in details.get("compartment", []))
    writer.writerow(["Reactome", event, details["displayName"], compartment,
                     "|".join(hits) or "no MED12 reference entity returned"])
