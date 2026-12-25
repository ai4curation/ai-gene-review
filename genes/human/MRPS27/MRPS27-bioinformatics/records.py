"""Extract MRPS27 experimental supplements, interaction data and annotation mappings."""
import argparse
import csv
import json
import io
import sys
from pathlib import Path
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
    mito = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 703)
    if mito[4] != "Q92552" or "MRPS27" not in mito[7].split(";"):
        raise ValueError("Unexpected MitoCoP protein group")
    out.writerow(["PMID:34800366", "MitoCoP Table S1, worksheet 2, row 703", "group", mito[0],
                  "group accessions", mito[2], "majority", mito[3], "leading", mito[4]])
    url = "https://www.ebi.ac.uk/biostudies/files/S-EPMC4593093/pnas.1515623112.sd01.xlsx"
    response = requests.get(url, timeout=40)
    response.raise_for_status()
    book = load_workbook(io.BytesIO(response.content), read_only=True, data_only=True)
    try:
        sheet = book["ALL Hits"]
        for i, row in enumerate(sheet.values, 1):
            if row[0] == "FBgn0025336" and row[1] == "CG4882":
                out.writerow(["PMID:26362788", "Dataset S1", sheet.title, i, row[0], row[1],
                              "average log2 ratio", row[4], "PC/NC annotation", row[5]])
                return
        raise ValueError("CG4882 absent from Chen et al. Dataset S1")
    finally:
        book.close()


@lru_cache(maxsize=None)
def entity(stable_id):
    return fetch("https://reactome.org/ContentService/data/query/" + stable_id)


def participants(out):
    paths = {
        "5419261": ('5389843', '5368277'),
        "5419264": ('9941868', '5368277'),
        "5419271": ('5419280', '5368277'),
        "5419273": ('5419282', '5368277'),
        "5419277": ('5419275', '5368277'),
        "5419281": ('5419262', '5368277'),
        "9937394": ('9937391', '5368277'),
        "9937412": ('9937399', '5368277'),
        "9937415": ('9937406', '5368277'),
        "9937719": ('9937716', '5368277'),
        "9937724": ('9937711', '5368277'),
    }
    for event, path in paths.items():
        parent = entity("R-HSA-" + event)
        trace = [parent["stId"]]
        for child in (*path, "5368239", "5368214"):
            target = "R-HSA-" + child
            children = [str(v if isinstance(v, int) else v["dbId"]) for k in ("input", "output", "hasComponent", "hasMember", "hasCandidate")
                        for v in parent.get(k, [])]
            if child not in children:
                raise ValueError(f"{target} is absent from the participants of {parent['stId']}")
            parent = entity(target)
            trace.append(target)
        subunit = entity("R-HSA-5368239")
        ref = parent["referenceEntity"]
        out.writerow(["Reactome", "R-HSA-" + event, subunit["stId"] + " " + subunit["displayName"],
                      parent["stId"] + " " + parent["displayName"], ref["identifier"] + " " + ref["displayName"], " > ".join(trace)])


def location():
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    for code, go_id in (("SL-0086", "GO:0005737"), ("SL-0173", "GO:0005739")):
        line, = (s for s in response.text.splitlines() if s.startswith("UniProtKB-SubCell:" + code + " ")
                 and s.endswith(" ; " + go_id))
        print(line)


def intact(writer):
    with (Path(__file__).resolve().parents[1] / "MRPS27-goa.tsv").open() as stream:
        targets = {(r["REFERENCE"].removeprefix("PMID:"), r["WITH/FROM"].removeprefix("UniProtKB:"))
                   for r in csv.DictReader(stream, delimiter="\t")
                   if r["GO TERM"] == "GO:0005515" and r["GO EVIDENCE CODE"] == "IPI"}
    page = 0
    hits = set()
    while True:
        response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                                 params={"query":"Q92552","page":page,"pageSize":200,"draw":1}, timeout=45)
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if record["negative"] or any(str(record["taxId"+s]) != "9606" for s in ("A","B")):
                continue
            a, b = record["uniqueIdA"], record["uniqueIdB"]
            partner = b if a == "Q92552" else a if b == "Q92552" else None
            pair = (str(record["publicationPubmedIdentifier"]), partner)
            if pair in targets:
                hits.add((*pair, a, b, record["detectionMethod"], record["expansionMethod"] or "none", record["ac"]))
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("Incomplete IntAct results")
    # Print missing identifier pairs so the original experiment can be checked independently.
    for pmid, partner in sorted(targets - {r[:2] for r in hits}):
        print(f"No IntAct record for the exact PMID:{pmid} / {partner} pair", file=sys.stderr)
    writer.writerow(["PMID","GO partner","human participant A","human participant B","assay","complex expansion","IntAct identifier"])
    writer.writerows(sorted(hits))


def depositions(out):
    for pdb, accession in (("3jd5", "Q32PI8"), ("3j9m", "Q92552")):
        api = "https://www.ebi.ac.uk/pdbe/api/"
        chain, = fetch(api + "mappings/uniprot/" + pdb)[pdb]["UniProt"][accession]["mappings"]
        entity, = (e for e in fetch(api + "pdb/entry/molecules/" + pdb)[pdb]
                   if e["entity_id"] == chain["entity_id"])
        source, = entity["source"]
        out.writerow([pdb.upper(), accession, source["organism_scientific_name"], entity["molecule_name"][0],
                      "author chain", chain["chain_id"], "label chain", chain["struct_asym_id"]])


def mappings(out):
    for rule in ("ARBA00028608", "ARBA00088365"):
        record = fetch("https://rest.uniprot.org/arba/" + rule + ".json")
        main = record["mainRule"]
        annotation, = (a["dbReference"] for a in main["annotations"]
                       if a.get("dbReference", {}).get("database") == "GO")
        for index, branch in enumerate(main["conditionSets"], 1):
            if any(v["value"] == "1.25.40.10:FF:000232" for c in branch["conditions"]
                   for v in c["conditionValues"]):
                out.writerow([rule, "condition set", index, json.dumps(branch, separators=(",", ":")),
                              "maps to", annotation["id"]])
                conditions = {c["type"]: c["conditionValues"][0]["value"] for c in branch["conditions"]}
                out.writerow(["ARBA source", f"{rule}, condition set {index}: FunFam {conditions['FunFam id']} "
                              f"and {conditions['taxon']} map to {annotation['id']}."])
    atlas = fetch("https://www.proteinatlas.org/ENSG00000113048.json")
    if "Q92552" not in atlas["Uniprot"]:
        raise ValueError("Human Protein Atlas accession mismatch")
    for field in ("Subcellular main location", "Subcellular additional location", "Reliability (IF)"):
        values = atlas[field]
        out.writerow(["HPA", atlas["Ensembl"], atlas["Gene"], field,
                      ", ".join(values) if isinstance(values, list) else values])
    for ac in ("Q32PI8", "O77477"):
        result = fetch("https://www.ebi.ac.uk/QuickGO/services/annotation/search", geneProductId=ac, limit=200)
        if result["numberOfHits"] != len(result["results"]):
            raise ValueError("Incomplete annotation response for " + ac)
        for row in sorted(result["results"], key=lambda x: (x["goId"], x["reference"])):
            if row["goId"] in ("GO:0005739", "GO:0005763") and row["goEvidence"] in ("IDA", "EXP", "ISS", "ISO"):
                donors = [v["db"] + ":" + v["id"] for group in row["withFrom"] or [] for v in group["connectedXrefs"]]
                out.writerow(["QuickGO", row["geneProductId"], row["qualifier"], row["goId"],
                              row["goEvidence"], row["reference"], *donors])

    fly = fetch("https://rest.uniprot.org/uniprotkb/O77477.json")
    crossref, = (x for x in fly["uniProtKBCrossReferences"] if x["database"] == "FlyBase")
    symbol, = (v["value"] for v in crossref["properties"] if v["key"] == "GeneName")
    out.writerow(["FlyBase", crossref["id"], symbol, fly["primaryAccession"]])

    url = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
    paper = "PMID:28714366"
    annotations = fetch(url, reference=paper, limit=200)
    if len(annotations["results"]) != annotations["numberOfHits"]:
        raise ValueError("Incomplete annotation response for " + paper)
    for row in sorted(annotations["results"], key=lambda item: (item["geneProductId"], item["goId"])):
        out.writerow(["QuickGO by reference", paper, row["geneProductId"], row["qualifier"],
                      row["goId"], row["goEvidence"]])
    comparator = fetch(url, reference=paper, geneProductId="Q9Y3D9", limit=1)
    out.writerow(["QuickGO by reference and accession", paper, "UniProtKB:Q9Y3D9",
                  "matching annotations", comparator["numberOfHits"]])


if __name__ == "__main__":
    datasets = {"depositions": depositions, "tables": tables, "mappings": mappings, "participants": participants, "intact": intact}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=(*datasets, "location"))
    kind = cli.parse_args().dataset
    if kind == "location":
        location()
    else:
        datasets[kind](csv.writer(sys.stdout, quoting=csv.QUOTE_NONE, quotechar=None, delimiter="\t", lineterminator="\n"))
