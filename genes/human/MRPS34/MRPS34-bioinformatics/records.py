"""Extract experimental supplement rows, Reactome participants and orthology records for mS34."""
import argparse
import csv
import io
import sys
from functools import lru_cache

import requests
from openpyxl import load_workbook


def fetch(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=45)
    response.raise_for_status()
    return response.json()


def workbook_row(source, worksheet, row):
    url = "https://pmc-oa-opendata.s3.amazonaws.com/" + source
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    book = load_workbook(io.BytesIO(response.content), read_only=True, data_only=True)
    try:
        sheet = book.worksheets[worksheet - 1]
        return next(sheet.iter_rows(min_row=row, max_row=row, values_only=True))
    finally:
        book.close()


def tables(out):
    mito = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 709)
    discovery = workbook_row("PMC9118663.1/mmc7.xlsx", 1, 800)
    assignment = workbook_row("PMC9118663.1/mmc8.xlsx", 1, 44)
    if mito[4] != "P82930" or (discovery[1], assignment[1]) != ("Q55FH5", "Q55FH5"):
        raise ValueError("Unexpected accession at the reported supplementary-table row")
    out.writerow(["PMID:34800366", "MitoCoP Table S1, worksheet 2, row 709", "group", mito[0],
                  "group accessions", mito[2], "majority", mito[3], "leading", mito[4]])
    out.writerow(["PMID:35602934", "Table S7, row 800", discovery[0], discovery[1],
                  "discovery method", discovery[2], "family", discovery[4], "human homolog", discovery[13]])
    out.writerow(["PMID:35602934", "Table S8, row 44", *assignment[:4]])


@lru_cache(maxsize=None)
def entity(stable_id):
    return fetch("https://reactome.org/ContentService/data/query/" + stable_id)


def participants(out):
    event_roots = {"5419261": "5389843", "5419264": "9941868", "5419271": "5419280",
                   "5419273": "5419282", "5419277": "5419275", "5419281": "5419262",
                   "9937394": "9937391", "9937412": "9937399", "9937415": "9937406",
                   "9937719": "9937716", "9937724": "9937711"}
    for event, root in event_roots.items():
        parent = entity("R-HSA-" + event)
        for child in (root, "5368277", "5368239", "5368186"):
            target = "R-HSA-" + child
            children = [v.get("stId") for k in ("input", "output", "hasComponent", "hasMember", "hasCandidate")
                        for v in parent.get(k, [])]
            if target not in children:
                raise ValueError(f"{target} is absent from the participants of {parent['stId']}")
            parent = entity(target)
        subunit = entity("R-HSA-5368239")
        ref = parent["referenceEntity"]
        out.writerow(["Reactome", "R-HSA-" + event, subunit["stId"] + " " + subunit["displayName"],
                      parent["stId"] + " " + parent["displayName"], ref["identifier"] + " " + ref["displayName"]])


def mappings(out):
    atlas = fetch("https://www.proteinatlas.org/ENSG00000074071.json")
    if "P82930" not in atlas["Uniprot"]:
        raise ValueError("HPA accession mismatch")
    for key in ("Subcellular main location", "Reliability (IF)"):
        field = atlas[key]
        out.writerow(["Human Protein Atlas", atlas["Ensembl"], atlas["Gene"], key,
                      ", ".join(field) if isinstance(field, list) else field])
    for species in ("mus_musculus", "bos_taurus"):
        result = fetch("https://rest.ensembl.org/homology/id/human/ENSG00000074071",
                       **{"target_species": species, "type": "orthologues", "sequence": "none",
                          "content-type": "application/json"})
        for hit in result["data"][0]["homologies"]:
            out.writerow(["Ensembl Compara", hit["source"]["id"], hit["source"]["protein_id"], hit["type"],
                          hit["target"]["species"], hit["target"]["id"], hit["target"]["protein_id"]])
    for ac, allowed in [("Q9JIK9", {"PMID:25816300"}), ("P82929", {"PMID:11402041", "PMID:24799711"})]:
        result = fetch("https://www.ebi.ac.uk/QuickGO/services/annotation/search", geneProductId=ac, limit=200)
        if len(result["results"]) != result["numberOfHits"]:
            raise ValueError(f"Incomplete annotation response for {ac}")
        for row in sorted(result["results"], key=lambda r: (r["goId"], r["reference"], r["goEvidence"])):
            if row["reference"] in allowed and row["goId"] in ("GO:0005739", "GO:0005763", "GO:0032543"):
                out.writerow(["QuickGO", row["geneProductId"], row["qualifier"], row["goId"], row["goEvidence"], row["reference"]])


def location():
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    line, = (s for s in response.text.splitlines() if s.startswith("UniProtKB-SubCell:SL-0173 ") and s.endswith(" ; GO:0005739"))
    print(line)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=("tables", "participants", "mappings", "location"))
    dataset = cli.parse_args().dataset
    if dataset == "location":
        location()
    else:
        {"tables": tables, "participants": participants, "mappings": mappings}[dataset](
            csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"))
