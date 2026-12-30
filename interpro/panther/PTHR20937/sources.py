"""Extract primary database identifiers and bHLH features for family representatives."""

import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import requests

ACCESSIONS = (
    "Q9VHG3", "A0A7M7GLL5", "A6NI15", "Q9JK54", "Q90ZL1", "Q9BRJ9",
    "P97309", "Q0VG99", "O08574", "Q9IB69", "I2AVW0", "O73623", "A4FVF1",
)


def records(accession):
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    entry = response.json()
    organism = entry["organism"]["scientificName"]
    genes = [g["geneName"]["value"] for g in entry.get("genes", []) if "geneName" in g]
    rows = []
    for ref in entry["uniProtKBCrossReferences"]:
        if ref["database"] in {"PANTHER", "FlyBase", "ZFIN", "Xenbase"}:
            rows.append((accession, organism, "|".join(genes), ref["database"], ref["id"], url))
    for feature in entry.get("features", []):
        description = feature.get("description", "")
        start = feature["location"]["start"].get("value")
        if feature["type"] == "Domain" and description.lower() == "bhlh":
            position = f'{start}..{feature["location"]["end"]["value"]}'
            rows.append((accession, organism, "|".join(genes), "Domain", f"{position} {description}", url))
        if accession == "Q0VG99" and feature["type"] == "Natural variant" and start == 125:
            alt = feature["alternativeSequence"]
            value = f'{alt["originalSequence"]}{start}{"/".join(alt["alternativeSequences"])} | {description}'
            rows.append((accession, organism, "|".join(genes), "Natural variant", value, url))
    return sorted(rows)


def main():
    with ThreadPoolExecutor(max_workers=4) as pool:
        sections = list(pool.map(records, ACCESSIONS))
    with Path(__file__).with_name("sources.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "gene", "source", "record", "url"))
        for section in sections:
            writer.writerows(section)


if __name__ == "__main__":
    main()
