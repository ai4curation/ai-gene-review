"""Fetch UniProt identifiers and PANTHER assignments for the reviewed representatives."""

import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

ACCESSIONS = (
    "Q9W068", "Q9Y693", "Q86UP9", "Q7Z7J7", "Q5U4E0", "Q7TSY2", "Q86WI0",
    "Q5PRC1", "A4IIS5", "Q8TAF8", "Q4KL25", "F1Q837", "Q6ZUX7", "Q8BGA2",
    "Q6ICI0", "B0UYJ1", "A0A2R8QDW2", "A0A6I8SPC5",
)


def read_record(accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    entry = response.json()
    gene = next((g["geneName"]["value"] for g in entry.get("genes", []) if "geneName" in g), "")
    for ref in entry["uniProtKBCrossReferences"]:
        if ref["database"] == "PANTHER" and ":SF" in ref["id"]:
            name = next(p["value"] for p in ref["properties"] if p["key"] == "EntryName")
            return (entry["primaryAccession"], entry["organism"]["scientificName"], gene, ref["id"], name, url)
    raise ValueError(f"Missing PANTHER subfamily for {accession}")


if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = sorted(pool.map(read_record, ACCESSIONS))
    with Path(__file__).with_name("sources.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "gene", "subfamily", "subfamily_name", "url"))
        writer.writerows(rows)
