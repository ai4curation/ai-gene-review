"""Extract MRPS35 experimental supplements, interaction data and annotation mappings."""

import argparse
import csv
import io
import subprocess
import sys
from pathlib import Path
from functools import lru_cache

import requests
from openpyxl import load_workbook


def fetch(url, **params):
    response = requests.get(
        url, params=params, headers={"Accept": "application/json"}, timeout=45
    )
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


def tables(out, baltz_table):
    import xlrd

    book = xlrd.open_workbook(str(baltz_table))
    sheet = book.sheet_by_name("identified proteins")
    (row_number,) = (
        i for i in range(sheet.nrows) if sheet.cell_value(i, 4) == "MRPS35"
    )
    row = sheet.row_values(row_number)
    out.writerow(
        [
            "PMID:22681889",
            "Table S1",
            sheet.name,
            row_number + 1,
            row[3],
            row[4],
            row[5],
            "mean log2FC",
            row[9],
        ]
    )
    mito = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 710)
    if mito[4] != "P82673" or "MRPS35" not in mito[7].split(";"):
        raise ValueError("Unexpected MitoCoP protein group")
    out.writerow(
        [
            "PMID:34800366",
            "MitoCoP Table S1, worksheet 2, row 710",
            "group",
            mito[0],
            "group accessions",
            mito[2],
            "majority",
            mito[3],
            "leading",
            mito[4],
        ]
    )


@lru_cache(maxsize=None)
def entity(stable_id):
    return fetch("https://reactome.org/ContentService/data/query/" + stable_id)


def participants(out):
    paths = {
        "5419261": ("5389843", "5368277"),
        "5419264": ("9941868", "5368277"),
        "5419271": ("5419280", "5368277"),
        "5419273": ("5419282", "5368277"),
        "5419277": ("5419275", "5368277"),
        "5419281": ("5419262", "5368277"),
        "9937394": ("9937391", "5368277"),
        "9937412": ("9937399", "5368277"),
        "9937415": ("9937406", "5368277"),
        "9937719": ("9937716", "5368277"),
        "9937724": ("9937711", "5368277"),
    }
    for event, path in paths.items():
        parent = entity("R-HSA-" + event)
        trace = [parent["stId"]]
        for child in (*path, "5368239", "5368185"):
            target = "R-HSA-" + child
            children = [
                str(v if isinstance(v, int) else v["dbId"])
                for k in (
                    "input",
                    "output",
                    "hasComponent",
                    "hasMember",
                    "hasCandidate",
                )
                for v in parent.get(k, [])
            ]
            if child not in children:
                raise ValueError(
                    f"{target} is absent from the participants of {parent['stId']}"
                )
            parent = entity(target)
            trace.append(target)
        subunit = entity("R-HSA-5368239")
        ref = parent["referenceEntity"]
        out.writerow(
            [
                "Reactome",
                "R-HSA-" + event,
                subunit["stId"] + " " + subunit["displayName"],
                parent["stId"] + " " + parent["displayName"],
                ref["identifier"] + " " + ref["displayName"],
                " > ".join(trace),
            ]
        )


def mappings():
    url = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    (line,) = (
        s
        for s in response.text.splitlines()
        if s.startswith("UniProtKB-SubCell:SL-0173 ") and s.endswith(" ; GO:0005739")
    )
    print(line)
    lines = subprocess.check_output(
        ["git", "-c", "gc.auto=0", "show", "HEAD:rules/arba/_interpro2go.txt"],
        text=True,
    ).splitlines()
    for line in lines:
        if line.startswith("InterPro:IPR039848 "):
            print(line)
    atlas = fetch("https://www.proteinatlas.org/ENSG00000061794.json")
    for field in ("Subcellular main location", "Reliability (IF)"):
        value = atlas[field]
        if isinstance(value, list):
            value = ", ".join(value)
        print("HPA", "ENSG00000061794", "MRPS35", field, value, sep="\t")
    for accession in ("Q03976", "Q2YDF6"):
        data = fetch(
            "https://www.ebi.ac.uk/QuickGO/services/annotation/search",
            geneProductId=accession,
            limit=200,
        )
        if len(data["results"]) != data["numberOfHits"]:
            raise ValueError("Incomplete QuickGO response")
        for row in sorted(data["results"], key=lambda r: (r["goId"], r["reference"])):
            if row["goId"] in ("GO:0003735", "GO:0005763") and row["goEvidence"] in (
                "IDA",
                "EXP",
            ):
                print(
                    "QuickGO",
                    row["geneProductId"],
                    row["qualifier"],
                    row["goId"],
                    row["goEvidence"],
                    row["reference"],
                    sep="\t",
                )


def intact(writer):
    with (Path(__file__).resolve().parents[1] / "MRPS35-goa.tsv").open() as stream:
        targets = {
            (
                r["REFERENCE"].removeprefix("PMID:"),
                r["WITH/FROM"].removeprefix("UniProtKB:"),
            )
            for r in csv.DictReader(stream, delimiter="\t")
            if r["GO TERM"] == "GO:0005515" and r["GO EVIDENCE CODE"] == "IPI"
        }
    page = 0
    hits = set()
    while True:
        response = requests.post(
            "https://www.ebi.ac.uk/intact/ws/interaction/list",
            params={"query": "P82673", "page": page, "pageSize": 200, "draw": 1},
            timeout=45,
        )
        response.raise_for_status()
        result = response.json()
        for record in result["data"]:
            if record["negative"] or any(
                str(record["taxId" + s]) != "9606" for s in ("A", "B")
            ):
                continue
            a, b = record["uniqueIdA"], record["uniqueIdB"]
            partner = b if a == "P82673" else a if b == "P82673" else None
            pair = (str(record["publicationPubmedIdentifier"]), partner)
            if pair in targets:
                hits.add(
                    (
                        *pair,
                        a,
                        b,
                        record["detectionMethod"],
                        record["expansionMethod"] or "none",
                        record["ac"],
                        record["hostOrganism"],
                        record["experimentalRoleA"],
                        record["experimentalRoleB"],
                        (", ".join(record.get("featuresA") or []) or "none"),
                    )
                )
        page += 1
        if page * 200 >= result["recordsFiltered"]:
            break
        if not result["data"]:
            raise ValueError("Incomplete IntAct results")
    if {r[:2] for r in hits} != targets:
        raise ValueError("Missing GOA interaction in IntAct")
    writer.writerow(
        [
            "PMID",
            "GO partner",
            "human participant A",
            "human participant B",
            "assay",
            "complex expansion",
            "IntAct identifier",
            "experiment host",
            "role A",
            "role B",
            "features A",
        ]
    )
    writer.writerows(sorted(hits))


if __name__ == "__main__":
    datasets = {"participants": participants, "intact": intact}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=(*datasets, "mappings", "tables"))
    cli.add_argument(
        "--baltz-table",
        type=Path,
        help="Original PMID:22681889 Table S1 (.xls), for the tables dataset",
    )
    args = cli.parse_args()
    kind = args.dataset
    if kind == "mappings":
        mappings()
    elif kind == "tables":
        if args.baltz_table is None:
            cli.error("tables requires --baltz-table")
        tables(
            csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"),
            args.baltz_table,
        )
    else:
        datasets[kind](csv.writer(sys.stdout, delimiter="\t", lineterminator="\n"))
