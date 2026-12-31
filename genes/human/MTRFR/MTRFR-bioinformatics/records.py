"""Retrieve MTRFR source records from MitoCoP, QuickGO, Reactome and IntAct."""
import argparse
import csv
import io
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import requests


def get(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=40)
    response.raise_for_status()
    return response.json()


def mitocop(writer):
    url = "https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    with ZipFile(io.BytesIO(response.content)) as z:
        strings = ["".join(s.itertext()) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
        row = ET.fromstring(z.read("xl/worksheets/sheet2.xml")).find(".//{*}row[@r='167']")
        values = {}
        for cell in row:
            value = cell.findtext("{*}v")
            if value is not None:
                values[cell.get("r")] = strings[int(value)] if cell.get("t") == "s" else value
    if values["E167"] != "Q9H3J6":
        raise ValueError("Unexpected leading accession in MitoCoP row 167")
    writer.writerow(["PMID:34800366", "MitoCoP Table S1, mmc2.xlsx, sheet2 row 167", "MTRFR (Q9H3J6)",
                     f"protein group {values['A167']} | group accessions | majority | leading",
                     " | ".join(values[k] for k in ("C167", "D167", "E167"))])


def records(writer):
    quickgo = "https://www.ebi.ac.uk/QuickGO/services/"
    term, = get(quickgo + "ontology/go/terms/GO:0016150")["results"]
    writer.writerow(["Gene Ontology", term["id"], term["name"], "definition", term["definition"]["text"]])
    mitocop(writer)
    def reactome(identifier):
        return get("https://reactome.org/ContentService/data/query/" + identifier)
    complex_id = "R-HSA-9937405"
    protein = next(p for p in reactome(complex_id)["hasComponent"] if p["stId"] == "R-HSA-9937410")
    event_ids = ["R-HSA-9937374", "R-HSA-9937403"]
    reference = reactome(protein["stId"])["referenceEntity"]
    for event, direction in zip(event_ids, ["output", "input"]):
        entity = next(e for e in reactome(event)[direction] if e["stId"] == complex_id)
        writer.writerow(["Reactome", event, entity["stId"] + " " + entity["displayName"],
                         protein["stId"] + " " + protein["displayName"],
                         reference["identifier"] + " " + reference["displayName"]])
    pathway = reactome("R-HSA-9937383")
    for event in pathway["hasEvent"]:
        if event["stId"] in event_ids:
            writer.writerow(["Reactome", pathway["stId"], pathway["displayName"], "hasEvent " + event["stId"],
                             event["displayName"]])
    for acc in ("A0EDX8", "H3GR69", "Q4Q6T4", "Q586G6", "Q8I1W0"):
        result = get(quickgo + "annotation/search", geneProductId=acc, aspect="cellular_component", limit=200)
        if len(result["results"]) != result["numberOfHits"]:
            raise ValueError(f"Incomplete cellular component results for {acc}")
        locs = sorted({(r["goId"], r["goEvidence"], r["reference"]) for r in result["results"]})
        writer.writerow(["QuickGO", acc, "cellular component", "term / evidence / reference",
                         " | ".join(" ".join(row) for row in locs) or "no records"])


def intact(writer):
    url = "https://www.ebi.ac.uk/intact/ws/interaction/list"
    pmids = {"28514442", "33961781"}
    page = 0
    hits = set()
    while True:
        response = requests.post(url, params={"query":"Q9H3J6", "page":page, "pageSize":200, "draw":1}, timeout=40)
        response.raise_for_status()
        data = response.json()
        for r in data["data"]:
            if r["negative"] or any(str(r["taxId"+s]) != "9606" for s in ("A","B")):
                continue
            pmid = str(r["publicationPubmedIdentifier"])
            a, b = r["uniqueIdA"], r["uniqueIdB"]
            if pmid in pmids and {a,b} == {"Q9H3J6", "Q9H1R3"}:
                hits.add((pmid,"Q9H1R3",a,b,r["detectionMethod"],r["expansionMethod"] or "none",r["ac"]))
        page += 1
        if page * 200 >= data["recordsFiltered"]:
            break
        if not data["data"]:
            raise ValueError("Incomplete IntAct result")
    if {r[0] for r in hits} != pmids:
        raise ValueError("Missing MYLK2 experiment")
    writer.writerow(["PMID","GO partner","human participant A","human participant B","assay","complex expansion","IntAct identifier"])
    writer.writerows(sorted(hits))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", choices=["records","intact"])
    dataset = parser.parse_args().dataset
    (records if dataset == "records" else intact)(csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"))
