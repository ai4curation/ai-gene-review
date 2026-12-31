"""Compare UniProt accessions on the two small primate branches with the human reference proteins."""
import csv
from pathlib import Path

import requests

ACCESSIONS = ("Q719H9", "Q96SI1", "Q96MP8", "A0A2I3RYY4", "A0A2I2Z0P3", "K7CSM7", "G3R2B0", "F6UFC0")


def records():
    for accession in ACCESSIONS:
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        entry = response.json()
        panther = sorted(ref["id"] for ref in entry["uniProtKBCrossReferences"] if ref["database"] == "PANTHER")
        genes = [gene["geneName"]["value"] for gene in entry.get("genes", []) if "geneName" in gene]
        yield (accession, entry["primaryAccession"], entry["organism"]["scientificName"],
               ",".join(genes) or "unassigned", entry["sequence"]["length"], ",".join(panther) or "unlisted", url)


if __name__ == "__main__":
    with Path(__file__).with_name("records.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("query", "accession", "organism", "gene", "length", "PANTHER", "url"))
        writer.writerows(records())

    url = "https://reactome.org/ContentService/data/query/R-HSA-8864343"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    event = response.json()
    with Path(__file__).with_name("reactome.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("reaction", "field", "identifier", "display_name", "source"))
        for field in ("compartment", "input", "output"):
            for item in event[field]:
                identifier = "GO:" + item["accession"] if field == "compartment" else item["stId"]
                writer.writerow((event["stId"], field, identifier, item["displayName"], url))
