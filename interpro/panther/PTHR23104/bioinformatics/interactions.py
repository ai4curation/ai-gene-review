"""Match the submitted accessions and the source publication for each IPI record."""
import csv
from pathlib import Path
import sys
import requests

ROOT = Path(__file__).resolve().parents[4]
GENES = ("MCFD2", "CGREF1")

rows = []
for gene in GENES:
    goa = ROOT / "genes" / "human" / gene / f"{gene}-goa.tsv"
    with goa.open() as f:
        rows.extend(row for row in csv.DictReader(f, delimiter="\t") if row["GO EVIDENCE CODE"] == "IPI" and row["GO TERM"] == "GO:0005515")
rows.sort(key=lambda row: (row["SYMBOL"], row["GO TERM"], row["REFERENCE"], row["WITH/FROM"]))
s = requests.Session()
url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
by_accession = {}
for accession in sorted({r["GENE PRODUCT ID"].split("-")[0] for r in rows}):
    records = {}
    page = 0
    while True:
        response = s.post(url, params={"query": accession, "pageSize": 100, "page": page, "draw": 1},
                          timeout=30)
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if not record["negative"]:
                records[record["ac"]] = record
        page += 1
        if page * 100 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise RuntimeError(f"Incomplete result for {accession}")
    by_accession[accession] = records

w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["gene", "GO", "PMID", "target", "partner", "IntAct",
            "target as tested", "partner as tested", "target feature ranges", "partner feature ranges",
            "detection", "host taxon", "target taxon", "partner taxon", "expansion"])
for r in rows:
    target = r["GENE PRODUCT ID"].split("-")[0]
    partner = r["WITH/FROM"].split(":")[1]
    pmid = r["REFERENCE"].split(":")[1]
    prefix = [r["SYMBOL"], r["GO TERM"], pmid, target, partner]
    n = 0
    for ac, x in sorted(by_accession[target].items()):
        if str(x["publicationPubmedIdentifier"]) != pmid:
            continue
        for a, b in [("A", "B"), ("B", "A")]:
            t, p = x["uniqueId" + a], x["uniqueId" + b]
            if t.split("-")[0] != target or ("-" in r["GENE PRODUCT ID"] and t != r["GENE PRODUCT ID"]):
                continue
            if p != partner and ("-" in partner or p.split("-")[0] != partner):
                continue
            w.writerow(prefix + [ac, t, p, "|".join(x["featureRanges" + a] or []),
                                 "|".join(x["featureRanges" + b] or []), x["detectionMethod"],
                                 x["hostOrganismTaxId"], x["taxId" + a], x["taxId" + b],
                                 x["expansionMethod"] or "none"])
            n += 1
            break
    if not n:
        w.writerow(prefix + ["no matched record"] + ["none"] * 9)
