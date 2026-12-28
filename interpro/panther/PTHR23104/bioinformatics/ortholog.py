"""Recover identifiers and experimental reference of the rat CGREF1 ortholog."""
import requests

response = requests.get("https://rest.uniprot.org/uniprotkb/P97586.json", timeout=25)
response.raise_for_status()
data = response.json()
acc = data["primaryAccession"]
print(acc, data["organism"]["scientificName"], data["genes"][0]["geneName"]["value"], sep="\t")
for record in data["uniProtKBCrossReferences"]:
    if record["database"] == "RGD":
        print(acc, record["database"], record["id"], sep="\t")
for record in data["references"]:
    citation = record["citation"]
    if any(x["database"] == "PubMed" and x["id"] == "19473726" for x in citation["citationCrossReferences"]):
        print(acc, "PMID:19473726", "; ".join(record["referencePositions"]), sep="\t")
