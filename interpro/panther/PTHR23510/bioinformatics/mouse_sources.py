"""Report the MGI experimental annotations relevant to the two MFSD8 transfers."""
import csv
import sys
import requests

writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["QuickGO annotation ID", "mouse protein", "GO term", "relation",
                 "GO evidence", "reference", "assigned by", "annotation date"])
for go in ["GO:0005739", "GO:0097352"]:
    response = requests.get(
        "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
        params={"geneProductId": "UniProtKB:Q8BH31", "taxonId": 10090,
                "goId": go, "goUsage": "exact", "assignedBy": "MGI", "limit": 100},
        headers={"Accept": "application/json"}, timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    if len(data["results"]) != data["numberOfHits"]:
        raise ValueError("Incomplete annotation response")
    for row in sorted(data["results"], key=lambda r: r["id"]):
        writer.writerow([row[k] for k in ("id", "geneProductId", "goId", "qualifier",
                                         "goEvidence", "reference", "assignedBy", "date")])
