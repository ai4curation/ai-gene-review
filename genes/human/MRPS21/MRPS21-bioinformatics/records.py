"""Extract MRPS21 experimental supplements, Reactome participants, PDB assignments and annotation mappings."""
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


def tables(out, baltz=None):
    import xlrd

    url = "https://ars.els-cdn.com/content/image/1-s2.0-S1097276512004376-mmc1.xls?download=1"
    if baltz:
        workbook = Path(baltz).read_bytes()
    else:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        workbook = response.content
    sheet = xlrd.open_workbook(file_contents=workbook).sheet_by_name("identified proteins")
    index, = (i for i in range(sheet.nrows) if sheet.cell_value(i, 4) == "MRPS21")
    row = sheet.row_values(index)
    out.writerow(["PMID:22681889", "Table S1", sheet.name, index + 1, row[3], row[4], row[5], "mean log2FC", row[9]])
    mito = workbook_row("PMC8664129.1/mmc2.xlsx", 2, 696)
    if mito[4] != "P82921" or "MRPS21" not in mito[7].split(";"):
        raise ValueError("Unexpected MitoCoP protein group")
    out.writerow(["PMID:34800366", "MitoCoP Table S1, worksheet 2, row 696", "group", mito[0],
                  "group accessions", mito[2], "majority", mito[3], "leading", mito[4]])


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
        for child in (*path, "5368239", "5368261"):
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
    for name, prefix in (("interpro2go", "InterPro:IPR001911 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
        response = requests.get("https://current.geneontology.org/ontology/external2go/" + name, timeout=60)
        response.raise_for_status()
        for line in response.text.splitlines():
            if line.startswith(prefix):
                out.writerow([line])
    rule = fetch("https://rest.uniprot.org/arba/ARBA00026971.json")["mainRule"]
    term, = [ann["dbReference"]["id"] for ann in rule["annotations"] if ann["dbReference"]["database"] == "GO"]
    for index, item in enumerate(rule["conditionSets"], 1):
        conditions = item["conditions"]
        values = [val["value"] for cond in conditions if not cond["isNegative"] for val in cond["conditionValues"]]
        if set(values) == {"IPR001911", "Eukaryota"}:
            out.writerow(["ARBA00026971", "condition set " + str(index), "IPR001911 AND Eukaryota (2759)", term])
    atlas = fetch("https://www.proteinatlas.org/ENSG00000266472.json")
    for key in ("Subcellular main location", "Subcellular additional location", "Reliability (IF)"):
        out.writerow(["HPA", atlas["Gene"], key, atlas.get(key) or "none listed"])
    for pdb in ("3j9m", "7qi4", "5mmm"):
        chain = "u" if pdb == "5mmm" else "AQ"
        molecules = fetch("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/" + pdb)[pdb]
        target, = [m for m in molecules if chain in m["in_chains"] and m["molecule_type"] == "polypeptide(L)"]
        matches = fetch("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + pdb)[pdb]["UniProt"]
        for acc, record in matches.items():
            if any(m["chain_id"] == chain for m in record["mappings"]):
                entry = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json")
                out.writerow([pdb.upper(), chain, "PDBe sequence accession", acc, "UniProt organism",
                              entry["organism"]["scientificName"], "PDB sample organism",
                              target["source"][0]["organism_scientific_name"]])
        if pdb != "5mmm":
            canonical = fetch("https://rest.uniprot.org/uniprotkb/P82921.json")["sequence"]["value"]
            observed = target["sequence"]
            if len(observed) != len(canonical):
                raise ValueError("Use a sequence alignment before comparing these chains")
            substitutions = [f"{a}{i}{b}" for i, (a, b) in enumerate(zip(canonical, observed), 1) if a != b]
            out.writerow([pdb.upper(), chain, "vs human P82921", ",".join(substitutions) or "identical"])


if __name__ == "__main__":
    datasets = {"tables": tables, "participants": participants, "mappings": mappings}
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dataset", choices=datasets)
    cli.add_argument("--baltz", help="Use a downloaded copy of the original Table S1 workbook")
    args = cli.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    if args.dataset == "tables":
        tables(writer, args.baltz)
    else:
        datasets[args.dataset](writer)
