"""Retrieve the cited human records and selected plant and protist donor annotations."""
import argparse
import csv
import io
from pathlib import Path
import sys
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import requests


def fetch(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=45)
    response.raise_for_status()
    return response.json()


def records(out):
    resource = "https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx"
    response = requests.get(resource, timeout=45)
    response.raise_for_status()
    with ZipFile(io.BytesIO(response.content)) as archive:
        strings = ["".join(s.itertext()) for s in ET.fromstring(archive.read("xl/sharedStrings.xml"))]
        root = ET.fromstring(archive.read("xl/worksheets/sheet2.xml"))
        row = root.find(".//{*}row[@r='743']")
        values = {c.get("r"): strings[int(c.findtext("{*}v"))] for c in row if c.get("t") == "s"}
        if values["E743"] != "Q9BT17" or "MTG1" not in values["H743"].split(";"):
            raise ValueError("MTG1 protein group is no longer at the cited MitoCoP row")
        out.writerow(["PMID:34800366", "MitoCoP Table S1, mmc2.xlsx, sheet2 row 743", "MTG1 (Q9BT17)",
                      "C743 protein group", values["C743"]])
    atlas = fetch("https://www.proteinatlas.org/ENSG00000148824.json")
    out.writerow(["Human Protein Atlas", atlas["Ensembl"], atlas["Gene"], "Subcellular location",
                  ", ".join(atlas["Subcellular location"])])
    quickgo = "https://www.ebi.ac.uk/QuickGO/services/"
    term, = fetch(quickgo + "ontology/go/terms/GO:0044065")["results"]
    out.writerow(["Gene Ontology", term["id"], term["name"], "definition", term["definition"]["text"]])
    selected = {"Q8H1F6": {"GO:0005739", "GO:1902775"}, "Q8L607": {"GO:0005739", "GO:0009507"},
                "Q38E75": {"GO:0005762"}}
    for acc, terms in selected.items():
        result = fetch(quickgo + "annotation/search", geneProductId=acc, limit=200)
        if len(result["results"]) != result["numberOfHits"]:
            raise ValueError(f"Incomplete QuickGO result for {acc}")
        rows = {(r["geneProductId"], r["goId"], r["goEvidence"], r["reference"]) for r in result["results"]
                if r["goId"] in terms and r["goEvidence"] in ("IBA", "IDA", "HDA")}
        for row in sorted(rows):
            out.writerow(["QuickGO", *row])


def intact(out):
    with (Path(__file__).resolve().parents[1] / "MTG1-goa.tsv").open() as src:
        rows = csv.DictReader(src, delimiter="\t")
        targets = {r["WITH/FROM"].removeprefix("UniProtKB:") for r in rows
                   if r["REFERENCE"] == "PMID:32296183" and r["GO TERM"] == "GO:0005515"}
    hits = set()
    page = 0
    while True:
        response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                                 params={"query": "Q9BT17", "pageSize": 200, "page": page, "draw": 1}, timeout=45)
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if record["negative"] or any(str(record["taxId" + side]) != "9606" for side in ("A", "B")):
                continue
            a, b = record["uniqueIdA"], record["uniqueIdB"]
            partner = b if a == "Q9BT17" else a if b == "Q9BT17" else None
            if partner in targets and str(record["publicationPubmedIdentifier"]) == "32296183":
                hits.add(("32296183", partner, a, b, record["detectionMethod"],
                          record["expansionMethod"] or "none", record["ac"]))
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("IntAct pagination stopped before the last page")
    if {r[1] for r in hits} != targets:
        raise ValueError("Missing IntAct evidence for one or more GOA partners")
    out.writerow(["PMID", "GO partner", "human participant A", "human participant B", "assay", "complex expansion", "IntAct identifier"])
    out.writerows(sorted(hits))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=("records", "intact"))
    dataset = parser.parse_args().dataset
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    (intact if dataset == "intact" else records)(writer)
