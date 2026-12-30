"""Find positive IntAct experiments for the human PTHR11362 protein-binding annotations."""

import argparse
import csv
from pathlib import Path

import requests


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("gene", choices=("MRPL38", "PEBP1", "PEBP4"))
gene = parser.parse_args().gene
goa = Path("genes/human") / gene / f"{gene}-goa.tsv"
with goa.open() as source:
    records = list(csv.DictReader(source, delimiter="\t"))
    (target,) = {r["GENE PRODUCT ID"] for r in records}
    pairs = {
        (
            r["REFERENCE"].removeprefix("PMID:"),
            r["WITH/FROM"].removeprefix("UniProtKB:"),
        )
        for r in records
        if r["GO TERM"] == "GO:0005515"
    }

session = requests.Session()
page, seen = 0, 0
found = set()
hits = set()
while True:
    resp = session.post(
        "https://www.ebi.ac.uk/intact/ws/interaction/list",
        params={"query": target, "pageSize": 175, "page": page, "draw": 1},
        timeout=60,
    )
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
            hits.add(
                (
                    pmid,
                    a,
                    b,
                    record["detectionMethod"],
                    record["expansionMethod"] or "none",
                    str(record["taxIdA"]),
                    str(record["taxIdB"]),
                    record["ac"],
                )
            )
    seen += len(entries)
    if seen >= result["recordsFiltered"]:
        break
    if not entries:
        raise ValueError(
            "IntAct returned an empty page before the end of its result set"
        )
    page += 1

if pairs != found:
    raise ValueError(f"Unmatched annotated experiment pairs: {sorted(pairs - found)}")
print(
    "PMID",
    "participant A",
    "participant B",
    "detection method",
    "complex expansion",
    "taxid A",
    "taxid B",
    "IntAct interaction",
    sep="\t",
)
for row in sorted(hits):
    print(*row, sep="\t")
