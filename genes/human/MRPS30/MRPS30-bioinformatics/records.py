"""Extract identifiers for the placozoan paralogs, frog homeologs and mL65 signatures."""
from html import unescape
import re

import requests


def record(url):
    response = requests.get(url, headers={"Accept": "application/json"}, timeout=60)
    response.raise_for_status()
    return response.json()


for accession in ("B3S7G0", "B3RIT1", "Q90Z99", "Q3B8C9"):
    protein = record(f"https://rest.uniprot.org/uniprotkb/{accession}.json")
    assert protein["primaryAccession"] == accession
    genes = [gene["geneName"]["value"] for gene in protein.get("genes", []) if "geneName" in gene]
    print("UniProt", accession, protein["organism"]["scientificName"], ", ".join(genes),
          protein["proteinExistence"], sep="\t")
    for ref in protein["uniProtKBCrossReferences"]:
        if ref["database"] in ("InterPro", "PANTHER"):
            print("UniProt", accession, ref["database"], ref["id"], sep="\t")

for accession in ("IPR010793", "IPR039982"):
    entry = record(f"https://www.ebi.ac.uk/interpro/api/entry/InterPro/{accession}/?format=json")["metadata"]
    for paragraph in entry["description"]:
        text = " ".join(unescape(re.sub("<[^>]+>", "", paragraph["text"])).split())
        if "mL65" in text:
            print("InterPro", accession, text, sep="\t")
