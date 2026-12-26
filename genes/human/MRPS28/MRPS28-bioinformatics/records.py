"""Extract MRPS28 experimental supplements, Reactome participants and structure assignments."""
import argparse
import csv
import io
import sys
from functools import lru_cache
from pathlib import Path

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


def read_xls(path, pii, sheet):
    import xlrd
    if path:
        data = Path(path).read_bytes()
    else:
        response = requests.get(f"https://ars.els-cdn.com/content/image/1-s2.0-{pii}-mmc1.xls?download=1", timeout=60)
        response.raise_for_status()
        data = response.content
    return xlrd.open_workbook(file_contents=data).sheet_by_name(sheet)


def tables(out, castello, baltz):
    sheet = read_xls(castello, "S0092867412005764", "HeLa mRNA interactome.txt")
    i, = [i for i in range(sheet.nrows) if sheet.cell_value(i, 0) == "ENSG00000147586"]
    out.writerow(["PMID:22658674", "Table S1", sheet.name, i+1, *sheet.row_values(i)[:8]])
    sheet = read_xls(baltz, "S1097276512004376", "identified proteins")
    i, = [i for i in range(sheet.nrows) if sheet.cell_value(i, 4) == "MRPS28"]
    row = sheet.row_values(i)
    out.writerow(["PMID:22681889", "Table S1", sheet.name, i+1, row[3], row[4], row[5], "mean log2FC", row[9]])
    row = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 704)
    if row[4] != "Q9Y2Q9" or "MRPS28" not in row[7].split(";"):
        raise ValueError("Unexpected MitoCoP protein group")
    out.writerow(["PMID:34800366", "Table S1", "worksheet 2 row 704", "group", row[0], "leading", row[4], "majority", row[3]])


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
        for child in (*path, "5368239", "5368201"):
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


def mappings(out):
    response = requests.get("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go", timeout=45)
    response.raise_for_status()
    line, = [line for line in response.text.splitlines() if line.startswith("UniProtKB-SubCell:SL-0173 ")]
    out.writerow([line])
    atlas = fetch("https://www.proteinatlas.org/ENSG00000147586.json")
    out.writerow(["HPA", atlas["Gene"], "Subcellular main location", atlas["Subcellular main location"], "Reliability (IF)", atlas["Reliability (IF)"]])
    for pdb, chain in (("3j9m","AW"), ("7qi4","AW"), ("3jd5","f")):
        molecules = fetch("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/" + pdb)[pdb]
        target, = [m for m in molecules if chain in m["in_chains"] and m["molecule_type"] == "polypeptide(L)"]
        entries = fetch("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + pdb)[pdb]["UniProt"]
        for acc, record in entries.items():
            if any(m["chain_id"] == chain for m in record["mappings"]):
                entry = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json")
                out.writerow([pdb.upper(), chain, "PDBe sequence accession", acc, "UniProt organism",
                              entry["organism"]["scientificName"], "PDB sample organism", target["source"][0]["organism_scientific_name"]])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=["tables", "participants", "mappings"])
    cli.add_argument("--castello", help="Local copy of Castello Table S1")
    cli.add_argument("--baltz", help="Local copy of Baltz Table S1")
    args = cli.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if args.dataset == "tables":
        tables(writer, args.castello, args.baltz)
    elif args.dataset == "participants":
        participants(writer)
    else:
        mappings(writer)
