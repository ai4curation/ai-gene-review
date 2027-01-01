"""Trace the imported Gogl et al. partner pairs to their IntAct MITAB 2.7 records."""
from collections import defaultdict
from pathlib import Path
import sys

import requests

directory = Path(__file__).resolve().parent
partners = {line.split(" | ")[1] for line in (directory / "affinities.tsv").read_text().splitlines()}
if len(sys.argv) > 1:
    records = Path(sys.argv[1]).read_text().splitlines()
else:
    url = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier:Q9ULH0"
    response = requests.get(url, params={"format": "tab27", "firstResult": 0, "maxResults": 2000}, timeout=90)
    response.raise_for_status()
    records = response.text.splitlines()
    if len(records) >= 2000:
        raise ValueError("IntAct result exceeded page size")
pairs = defaultdict(list)
for line in records:
    fields = line.split("\t")
    if len(fields) < 38 or "pubmed:36115835" not in fields[8]:
        continue
    for i in (0, 1):
        accession = fields[i].removeprefix("uniprotkb:")
        if accession in partners and fields[1-i] == "uniprotkb:Q9ULH0":
            pairs[accession].append((fields[29], fields[35], fields[13]))
for accession in sorted(partners):
    entries = pairs[accession]
    if not entries:
        raise ValueError(f"No records for {accession}")
    affinities = ", ".join(sorted({r[0] for r in entries}))
    negatives = ", ".join(sorted({r[1] for r in entries}))
    ids = ", ".join(sorted(ident for _, _, field in entries for ident in field.split("|") if ident.startswith("imex:")))
    print(f"PMID:36115835 | Q9ULH0 | {accession} | {len(entries)} records | negative={negatives} | {affinities} | {ids}")
