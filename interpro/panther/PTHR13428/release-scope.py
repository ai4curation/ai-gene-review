"""Compare the human leaves in PTHR48036:SF10 with their current UniProt classifications."""
import csv
import sys
from pathlib import Path

import requests
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite")).tree("PTHR48036")
human = {n.long_id.rsplit("=", 1)[-1]: tree.ptn_of[key]
         for key, n in tree.nodes.items()
         if n.long_id and n.long_id.startswith("HUMAN|") and tree.subfamily_of[key] == "PTHR48036:SF10"}
response = requests.get("https://rest.uniprot.org/uniprotkb/accessions",
                        params={"accessions": ",".join(sorted(human)), "format": "json",
                                "fields": "accession,gene_primary,xref_panther"}, timeout=30)
response.raise_for_status()
records = {r["primaryAccession"]: r for r in response.json()["results"]}
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["accession", "symbol", "PANTHER 19 leaf", "release subfamily", "UniProt subfamily"])
for accession, leaf in sorted(human.items()):
    record = records[accession]
    subfamilies = [r["id"] for r in record["uniProtKBCrossReferences"]
                   if r["database"] == "PANTHER" and ":SF" in r["id"]]
    out.writerow([accession, record["genes"][0]["geneName"]["value"], leaf,
                  "PTHR48036:SF10", "|".join(subfamilies) or "unassigned"])
