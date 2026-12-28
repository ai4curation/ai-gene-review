"""Match each human MRPL15 GOA interaction to nonnegative human IntAct experimental records."""

import csv
from pathlib import Path
import requests

gene = Path(__file__).resolve().parents[1]
with (gene / "MRPL15-goa.tsv").open() as handle:
    rows = list(csv.DictReader(handle, delimiter="\t"))
targets = {
    (r["REFERENCE"].removeprefix("PMID:"), partner.removeprefix("UniProtKB:"))
    for r in rows
    if r["GO EVIDENCE CODE"] == "IPI"
    for partner in r["WITH/FROM"].split("|")
}
hits = set()
page = 0
while True:
    response = requests.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": "Q9P015", "pageSize": 200, "page": page, "draw": 1},
        timeout=45,
    )
    response.raise_for_status()
    data = response.json()
    for r in data["data"]:
        a, b = r["uniqueIdA"], r["uniqueIdB"]
        if r["negative"] or str(r["taxIdA"]) != "9606" or str(r["taxIdB"]) != "9606":
            continue
        if a.split("-")[0] == "Q9P015":
            other = b
        elif b.split("-")[0] == "Q9P015":
            other = a
        else:
            continue
        for pmid, partner in targets:
            if pmid == str(r["publicationPubmedIdentifier"]) and partner in (
                other,
                other.split("-")[0],
            ):
                hits.add(
                    (
                        pmid,
                        partner,
                        a,
                        b,
                        r["detectionMethod"],
                        r["expansionMethod"] or "none",
                        r["ac"],
                    )
                )
    page += 1
    if page * 200 >= data["recordsFiltered"]:
        break
    if not data["data"]:
        raise ValueError("Empty IntAct page within the result set")
for hit in sorted(hits):
    print(*hit, sep="\t")
