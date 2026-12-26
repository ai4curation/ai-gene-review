"""Find positive IntAct experiments for the human MRPL38 protein-binding annotations."""

import csv
from pathlib import Path

import requests


root = Path(__file__).resolve().parent.parent
target = "Q96DV4"
with (root / "MRPL38-goa.tsv").open() as source:
    pairs = {(r["REFERENCE"].removeprefix("PMID:"), r["WITH/FROM"].removeprefix("UniProtKB:"))
             for r in csv.DictReader(source, delimiter="\t") if r["GO TERM"] == "GO:0005515"}

session = requests.Session()
page, seen = 0, 0
found = set()
hits = set()
while True:
    resp = session.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                        params={"query": target, "pageSize": 175, "page": page, "draw": 1}, timeout=60)
    resp.raise_for_status()
    result = resp.json()
    entries = result["data"]
    for record in entries:
        a, b = record["uniqueIdA"], record["uniqueIdB"]
        pmid = str(record["publicationPubmedIdentifier"])
        if record["negative"] or target not in (a, b):
            continue
        partner = b if a == target else a
        if (pmid, partner) in pairs:
            found.add((pmid, partner))
            hits.add((pmid, a, b, record["detectionMethod"], record["expansionMethod"] or "none",
                      str(record["taxIdA"]), str(record["taxIdB"]), record["ac"]))
    seen += len(entries)
    if seen >= result["recordsFiltered"]:
        break
    if not entries:
        raise ValueError("IntAct returned an empty page before the end of its result set")
    page += 1

if pairs != found:
    raise ValueError(f"Unmatched annotated experiment pairs: {sorted(pairs - found)}")
print("PMID", "participant A", "participant B", "detection method", "complex expansion",
      "taxid A", "taxid B", "IntAct interaction", sep="\t")
for row in sorted(hits):
    print(*row, sep="\t")
