"""Regenerate both gene-specific IntAct receipts using the publication and exact GOA partner."""
import csv
from pathlib import Path
import requests

url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
for symbol, accession in (("KBTBD13", "C9JR72"), ("KLHL42", "Q9P2K6")):
    folder = Path("genes/human") / symbol
    with (folder / f"{symbol}-goa.tsv").open() as source:
        partners = {(row["REFERENCE"].removeprefix("PMID:"), value.removeprefix("UniProtKB:"))
                    for row in csv.DictReader(source, delimiter="\t") if row["GO EVIDENCE CODE"] == "IPI"
                    for value in row["WITH/FROM"].split("|") if value.startswith("UniProtKB:")}
    result = set()
    page = 0
    seen = 0
    while True:
        response = requests.post(url, params={"query": accession, "pageSize": 175, "page": page, "draw": 1}, timeout=60)
        response.raise_for_status()
        data = response.json()
        for row in data["data"]:
            a, b = row["uniqueIdA"], row["uniqueIdB"]
            if row["negative"] or accession not in {a.split("-")[0], b.split("-")[0]}:
                continue
            partner = b if a.split("-")[0] == accession else a
            pmid = row["publicationPubmedIdentifier"]
            if (pmid, partner) in partners or (pmid, partner.split("-")[0]) in partners:
                result.add((pmid, a, b, row["detectionMethod"], row["expansionMethod"] or "none",
                            str(row["taxIdA"]), str(row["taxIdB"]), row["ac"]))
        seen += len(data["data"])
        if seen >= data["recordsFiltered"]:
            break
        assert data["data"]
        page += 1
    with (folder / f"{symbol}-intact-records.tsv").open("w") as out:
        print(f"# Source: EMBL-EBI IntAct interaction search, {url} (query {accession}). Positive entries matched to publication and both tested accessions.",file=out)
        print("PMID","participant A","participant B","detection method","complex expansion","taxid A","taxid B","IntAct interaction", sep="\t",file=out)
        for fields in sorted(result):
            print(*fields, sep="\t", file=out)
