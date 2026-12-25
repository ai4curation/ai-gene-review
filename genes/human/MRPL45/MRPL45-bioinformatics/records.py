"""Extract MRPL45 experimental supplements, interaction data and annotation mappings."""
import argparse
import csv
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
    mito = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 668)
    if mito[4] != "Q9BRJ2" or mito[7] != "MRPL45":
        raise ValueError("Unexpected MitoCoP protein group")
    out.writerow(["PMID:34800366", "MitoCoP Table S1, worksheet 2, row 668", "group", mito[0],
                  "group accessions", mito[2], "majority", mito[3], "leading", mito[4]])


def rbpbase(out):
    url = "https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    book = load_workbook(io.BytesIO(response.content), read_only=True, data_only=True)
    try:
        sheet = book.worksheets[0]
        sheet.reset_dimensions()
        rows = sheet.values
        header = next(rows)
        matched = False
        for number, row in enumerate(rows, 2):
            if row[0] == "MRPL45" or "ENSG00000174100" in str(row[1]).split("|"):
                matched = True
                for i in (3, 5):
                    out.writerow(["RBPbase", row[0], row[1], header[i].replace("\n", " | "),
                                  f"{chr(ord('A')+i)}{number}", row[i]])
        if not matched:
            raise ValueError("MRPL45 absent from workbook")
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
        "9937374": ('9937377', '9937409'),
        "9937394": ('9937391', '5368277'),
        "9937403": ('9937397',),
        "9937412": ('9937399', '5368277'),
        "9937415": ('9937406', '5368277'),
        "9937719": ('9937716', '5368277'),
        "9937724": ('9937711', '5368277'),
    }
    for event, path in paths.items():
        parent = entity("R-HSA-" + event)
        trace = [parent["stId"]]
        for child in (*path, "5368233", "5368224"):
            target = "R-HSA-" + child
            children = [str(v if isinstance(v, int) else v["dbId"]) for k in ("input", "output", "hasComponent", "hasMember", "hasCandidate")
                        for v in parent.get(k, [])]
            if child not in children:
                raise ValueError(f"{target} is absent from the participants of {parent['stId']}")
            parent = entity(target)
            trace.append(target)
        subunit = entity("R-HSA-5368233")
        ref = parent["referenceEntity"]
        out.writerow(["Reactome", "R-HSA-" + event, subunit["stId"] + " " + subunit["displayName"],
                      parent["stId"] + " " + parent["displayName"], ref["identifier"] + " " + ref["displayName"], " > ".join(trace)])


def location():
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    line, = (s for s in response.text.splitlines() if s.startswith("UniProtKB-SubCell:SL-0173 ") and s.endswith(" ; GO:0005739"))
    print(line)


def intact(writer):
    with (Path(__file__).resolve().parents[1] / "MRPL45-goa.tsv").open() as stream:
        targets = {(r["REFERENCE"].removeprefix("PMID:"), r["WITH/FROM"].removeprefix("UniProtKB:"))
                   for r in csv.DictReader(stream, delimiter="\t")
                   if r["GO TERM"] == "GO:0005515" and r["REFERENCE"] in
                   ("PMID:25416956", "PMID:32296183")}
    page = 0
    hits = set()
    while True:
        response = requests.post("https://www.ebi.ac.uk/intact/ws/interaction/list",
                                 params={"query":"Q9BRJ2","page":page,"pageSize":200,"draw":1}, timeout=45)
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if record["negative"] or any(str(record["taxId"+s]) != "9606" for s in ("A","B")):
                continue
            a, b = record["uniqueIdA"], record["uniqueIdB"]
            partner = b if a == "Q9BRJ2" else a if b == "Q9BRJ2" else None
            pair = (str(record["publicationPubmedIdentifier"]), partner)
            if pair in targets:
                hits.add((*pair, a, b, record["detectionMethod"], record["expansionMethod"] or "none", record["ac"]))
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("Incomplete IntAct results")
    if {r[:2] for r in hits} != targets:
        raise ValueError("Missing GOA interaction in IntAct")
    writer.writerow(["PMID","GO partner","human participant A","human participant B","assay","complex expansion","IntAct identifier"])
    writer.writerows(sorted(hits))


if __name__ == "__main__":
    datasets = {"tables": tables, "rbpbase": rbpbase, "participants": participants, "intact": intact}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=(*datasets, "location"))
    kind = cli.parse_args().dataset
    if kind == "location":
        location()
    else:
        datasets[kind](csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"))
