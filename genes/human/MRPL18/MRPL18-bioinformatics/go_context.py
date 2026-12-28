"""Look up the GO relations and exact human comparator annotations in QuickGO."""

import csv
import sys

import requests

ROOT = "https://www.ebi.ac.uk/QuickGO/services"
COMPARATORS = {"MRPL38": "Q96DV4", "MRPL40": "Q9NQ50", "MRPL48": "Q96GC5"}


def query(path, **params):
    response = requests.get(f"{ROOT}/{path}", headers={"Accept": "application/json"},
                            params=params, timeout=30)
    response.raise_for_status()
    return response.json()


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    for parent, child in [("GO:0005759", "GO:0005761"), ("GO:0005761", "GO:0005762"),
                          ("GO:0005829", "GO:0022626")]:
        entry, = query(f"ontology/go/terms/{parent}/children")["results"]
        for link in entry["children"]:
            if link["id"] == child:
                writer.writerow([child, link["name"], link["relation"], parent, entry["name"]])
    term = "GO:0000049"
    for gene, accession in COMPARATORS.items():
        result = query("annotation/search", taxonId="9606", geneProductId=f"UniProtKB:{accession}",
                       goId=term, goUsage="exact", includeFields="goName", limit=100)
        writer.writerow([gene, accession, term, "exact human annotations", result["numberOfHits"]])


if __name__ == "__main__":
    main()
