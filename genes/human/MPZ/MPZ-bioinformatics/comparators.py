"""Count descendant-inclusive QuickGO annotations for MPZ and comparison proteins."""
import csv
from pathlib import Path

import requests

TERMS = {
    "GO:0043218": ["P25189", "P27573", "P06907", "Q01453", "P02686"],
    "GO:0050839": ["P25189", "P27573", "P06907", "P13591", "P15151"],
}


def annotation_counts():
    url = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
    for term, accessions in TERMS.items():
        for accession in accessions:
            params = dict(goId=term, goUsage="descendants", geneProductId=accession, limit=100)
            response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=60)
            response.raise_for_status()
            data = response.json()
            if data["numberOfHits"] != len(data["results"]):
                raise ValueError(f"Pagination needed for {accession}, {term}")
            evidence = sorted({row["goId"] + " " + row["goEvidence"] for row in data["results"]})
            yield term, accession, data["numberOfHits"], " | ".join(evidence), response.url


if __name__ == "__main__":
    rows = list(annotation_counts())
    with Path(__file__).with_name("comparators.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("go_term", "accession", "rows_including_descendants", "terms_and_evidence", "query"))
        writer.writerows(rows)
