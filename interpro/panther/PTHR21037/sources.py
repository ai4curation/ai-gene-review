"""Resolve uL14 and DUF5522 domain assignments and the GO mapping inputs."""

import csv
from collections import Counter
from io import StringIO
import json
from pathlib import Path

import requests


def get(url, **kw):
    response = requests.get(url, timeout=60, **kw)
    response.raise_for_status()
    return response


family = Path(__file__).with_name("family.tsv")
subfamilies = {
    v[1]: v[3]
    for line in family.read_text().splitlines()
    if (v := line.split("\t"))[0] == "leaf"
}
fields = "accession,gene_primary,organism_id,xref_pfam,xref_interpro,xref_panther"
query = " OR ".join("accession:" + acc for acc in subfamilies)
response = get(
    "https://rest.uniprot.org/uniprotkb/search",
    params={"query": query, "fields": fields, "format": "tsv", "size": 500},
)
rows = {r["Entry"]: r for r in csv.DictReader(StringIO(response.text), delimiter="\t")}
counts = Counter()
for acc, sf in sorted(subfamilies.items()):
    if acc not in rows:
        print("domain", acc, sf, "unavailable", sep="\t")
        continue
    record = rows[acc]
    pfams = set(record["Pfam"].strip(";").split(";"))
    for pf in ("PF00238", "PF17653"):
        if pf in pfams:
            counts[sf, pf] += 1
    print(
        "domain",
        acc,
        sf,
        record["Organism (ID)"],
        record["Gene Names (primary)"] or "-",
        record["Pfam"] or "-",
        record["InterPro"] or "-",
        record["PANTHER"] or "-",
        sep="\t",
    )
for sf in sorted(set(subfamilies.values())):
    print(
        "domain counts",
        sf,
        sum(v == sf for v in subfamilies.values()),
        "PF00238=" + str(counts[sf, "PF00238"]),
        "PF17653=" + str(counts[sf, "PF17653"]),
        sep="\t",
    )
base = "https://current.geneontology.org/ontology/external2go/"
for name, prefixes in [
    ("interpro2go", ("InterPro:IPR000218 ", "InterPro:IPR036853 ")),
    ("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0173 ",)),
]:
    for line in get(base + name).text.splitlines():
        if line.startswith(prefixes):
            print(line)
protein = get("https://rest.uniprot.org/uniprotkb/Q6P1L8.json").json()
refs = {r["id"] for r in protein["uniProtKBCrossReferences"]}
taxon = get("https://rest.uniprot.org/taxonomy/9606.json").json()
ancestry = {str(node["taxonId"]) for node in taxon["lineage"]} | {"9606"}
rule = get("https://rest.uniprot.org/arba/ARBA00026962").json()
for entry in rule["mainRule"]["conditionSets"]:
    matches = True
    for c in entry["conditions"]:
        vals = c["conditionValues"]
        if c["type"] == "taxon":
            hit = any(str(v.get("cvId")) in ancestry for v in vals)
        else:
            hit = any(v["value"] in refs for v in vals)
        matches = matches and (not hit if c.get("isNegative") else hit)
    if matches:
        print(
            "ARBA00026962",
            "Q6P1L8",
            "matching input",
            json.dumps(entry, sort_keys=True),
            sep="\t",
        )
