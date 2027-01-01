"""Print IntAct experiments matching the human MICOS13 IPI rows in the imported GOA file."""
from pathlib import Path
import csv
import requests

accession = "Q5XKP0"
url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
goa = Path(__file__).resolve().parent.parent / "MICOS13-goa.tsv"
with goa.open() as handle:
    wanted = {(row["REFERENCE"].removeprefix("PMID:"), row["WITH/FROM"].removeprefix("UniProtKB:"))
              for row in csv.DictReader(handle, delimiter="\t") if row["GO EVIDENCE CODE"] == "IPI"}
hits = set()
page = 0
seen = 0
while True:
    response = requests.post(url, params={"query":accession,"pageSize":175,"page":page,"draw":1},timeout=60)
    response.raise_for_status()
    data = response.json()
    for row in data["data"]:
        a, b = row["uniqueIdA"], row["uniqueIdB"]
        if row["negative"] or accession not in (a,b):
            continue
        partner = b if a == accession else a
        pmid = row["publicationPubmedIdentifier"]
        if (pmid,partner) in wanted:
            hits.add((pmid,a,b,row["detectionMethod"],row["expansionMethod"] or "none",
                      str(row["taxIdA"]),str(row["taxIdB"]),row["ac"]))
    seen += len(data["data"])
    if seen >= data["recordsFiltered"]:
        break
    assert data["data"]
    page += 1
print(f"# Source: EMBL-EBI IntAct interaction search, {url} (query {accession}). Positive entries matched to publication and both tested accessions.")
print("PMID","participant A","participant B","detection method","complex expansion","taxid A","taxid B","IntAct interaction",sep="\t")
for hit in sorted(hits):
    print(*hit,sep="\t")
