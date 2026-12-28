"""Compare PANTHER 19 LRRC56 subfamilies with current representative protein records."""
import csv
import sys
from pathlib import Path

import requests
from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite")).tree("PTHR22708")
chosen = {}
gene_ids = {}
for key, node in tree.nodes.items():
    if not node.long_id:
        continue
    organism, gene_id, uniprot = node.long_id.split("|", 2)
    accession = uniprot.split("=", 1)[1]
    if organism in {"HUMAN", "MOUSE", "CHLRE", "XENLA"} or tree.subfamily_of[key].endswith(":SF2") or accession == "Q387Y5":
        gene_ids[accession] = gene_id
        chosen[accession] = (organism, tree.ptn_of[key], tree.subfamily_of[key])
response = requests.get("https://rest.uniprot.org/uniprotkb/accessions",
                        params={"accessions": ",".join(sorted(chosen)), "format": "json",
                                "fields": "accession,gene_primary,xref_panther,length"},
                        timeout=30)
response.raise_for_status()
records = {r["primaryAccession"]: r for r in response.json()["results"]}
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "organism", "PANTHER 19 leaf", "release subfamily", "current symbol", "length", "current subfamily", "release gene ID"])
for ac in sorted(chosen):
    record = records[ac]
    symbol = next((g["geneName"]["value"] for g in record.get("genes", []) if "geneName" in g), "unassigned")
    sfs = [r["id"] for r in record.get("uniProtKBCrossReferences", []) if r["database"] == "PANTHER" and ":SF" in r["id"]]
    writer.writerow([ac, *chosen[ac], symbol, record["sequence"]["length"], "|".join(sfs) or "unassigned", gene_ids[ac]])
