"""Retrieve human IntAct pairs, mouse orthology and the UniProt location mapping."""
from __future__ import annotations

import csv
import io
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

import requests

HERE = Path(__file__).resolve().parent
GENE = HERE.parent
ACCESSION = "Q8TAF8"
INTACT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/"
ENSEMBL = "https://rest.ensembl.org/homology/symbol/homo_sapiens/LHFPL5"
LOCATION = "https://rest.uniprot.org/locations/SL-0039.json"


def fetch(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=90)
    response.raise_for_status()
    return response


def pair_records():
    with (GENE / "LHFPL5-goa.tsv").open() as stream:
        goa = csv.DictReader(stream, delimiter="\t")
        requested = {
            (row["REFERENCE"].removeprefix("PMID:"), row["WITH/FROM"].removeprefix("UniProtKB:"))
            for row in goa if row["GO TERM"] == "GO:0005515"
        }
    papers = sorted({pmid for pmid, _ in requested})
    query = f"id:{ACCESSION} AND taxidA:9606 AND taxidB:9606 AND (" + " OR ".join(
        f"pubid:{pmid}" for pmid in papers
    ) + ")"
    entries = defaultdict(set)
    methods = defaultdict(set)
    start = 0
    while True:
        response = fetch(INTACT + quote(query, safe=""), format="tab25", firstResult=start, maxResults=500)
        block = list(csv.reader(io.StringIO(response.text), delimiter="\t"))
        for row in block:
            if len(row) < 15 or "taxid:9606(" not in row[9] or "taxid:9606(" not in row[10]:
                continue
            proteins = [value.removeprefix("uniprotkb:") for value in row[:2]]
            if ACCESSION not in proteins:
                continue
            proteins.remove(ACCESSION)
            for pmid in re.findall(r"pubmed:(\d+)", row[8]):
                key = pmid, proteins[0]
                if key in requested:
                    entries[key].update(re.findall(r"intact:(EBI-\d+)", row[13]))
                    methods[key].add(row[6].split("(", 1)[1].removesuffix(")"))
        if len(block) < 500:
            break
        start += len(block)
    missing = requested - entries.keys()
    if missing:
        raise ValueError(f"No human IntAct interaction accession for {sorted(missing)}")
    for key in sorted(requested):
        pmid, partner = key
        yield "IntAct", f"PMID:{pmid}", f"{ACCESSION} + {partner}", " | ".join(sorted(methods[key])), " | ".join(sorted(entries[key]))


def mapping_records():
    data = fetch(ENSEMBL, target_species="mus_musculus", type="orthologues", sequence="none", format="full").json()
    for entry in data["data"][0]["homologies"]:
        source, target = entry["source"], entry["target"]
        yield "Ensembl Compara", source["protein_id"], target["protein_id"], entry["type"], f"{source['perc_id']}% identity"
    location = fetch(LOCATION).json()
    for term in location["geneOntologies"]:
        yield "UniProt location", location["id"], location["name"], term["goId"], term["name"]


if __name__ == "__main__":
    rows = [*pair_records(), *mapping_records()]
    with (HERE / "records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "reference_or_source_id", "pair_or_target", "method_or_mapping", "accessions_or_value"])
        writer.writerows(rows)
