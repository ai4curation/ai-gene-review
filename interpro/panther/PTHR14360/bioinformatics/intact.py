"""Export positive IntAct records matching the partner and publication of either human family member."""
import csv
from pathlib import Path
import sys

import requests

symbol = sys.argv[1]
accession = {"MCUR1":"Q96AQ8", "CCDC90B":"Q9GZT6"}[symbol]
gene = Path("genes/human") / symbol
with (gene / f"{symbol}-goa.tsv").open() as source:
    rows = csv.DictReader(source, delimiter="\t")
    wanted = {(r["REFERENCE"].removeprefix("PMID:"), partner.removeprefix("UniProtKB:"))
              for r in rows if r["GO EVIDENCE CODE"] == "IPI"
              for partner in r["WITH/FROM"].split("|")}
url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
matches = set()
page = 0
while True:
    response = requests.post(url, params=dict(query=accession, pageSize=175, page=page, draw=1), timeout=60)
    response.raise_for_status()
    data = response.json()
    for record in data["data"]:
        a, b = record["uniqueIdA"], record["uniqueIdB"]
        if record["negative"] or accession not in (a.split("-")[0], b.split("-")[0]):
            continue
        partner = b if a.split("-")[0] == accession else a
        paper = record["publicationPubmedIdentifier"]
        if (paper, partner) in wanted or (paper, partner.split("-")[0]) in wanted:
            matches.add((paper, a, b, record["detectionMethod"], record["expansionMethod"] or "none",
                         str(record["taxIdA"]), str(record["taxIdB"]), record["ac"]))
    page += 1
    if page * 175 >= data["recordsFiltered"]:
        break
    if not data["data"]:
        raise ValueError("Incomplete IntAct result")
print(f"# Source: EMBL-EBI IntAct interaction search, {url} (query {accession}). Positive entries matched to publication and both tested accessions.")
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["PMID", "participant A", "participant B", "detection method", "complex expansion",
                 "taxid A", "taxid B", "IntAct interaction"])
writer.writerows(sorted(matches))
