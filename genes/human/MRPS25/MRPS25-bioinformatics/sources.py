"""Fetch the InterPro and SubCell mappings, HPA record, structure chains and MitoCoP row."""
import hashlib
import io
from functools import lru_cache

import openpyxl
import requests


@lru_cache(maxsize=None)
def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def main():
    base = "https://current.geneontology.org/ontology/external2go/"
    for mapping, prefix in (("interpro2go", "InterPro:IPR040049 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
        for line in get(base + mapping).text.splitlines():
            if line.startswith(prefix):
                print(line)
    hpa = get("https://www.proteinatlas.org/ENSG00000131368.json").json()
    print("HPA", hpa["Gene"], hpa["Subcellular main location"], hpa["Reliability (IF)"], sep="\t")
    worksheet = get("https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx").content
    book = openpyxl.load_workbook(io.BytesIO(worksheet), read_only=True, data_only=True)
    print("PMID:34800366 Table S1 mmc2.xlsx sha256", hashlib.sha256(worksheet).hexdigest())
    for number, row in enumerate(book.worksheets[1].values, 1):
        if row[4] == "P82663" and "MRPS25" in str(row[7]).split(";"):
            print(f"PMID:34800366 Table S1 worksheet 2 row {number}", f"group {row[0]}",
                  f"accessions {row[2]}", f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    base = "https://www.ebi.ac.uk/pdbe/api/"
    for pdb, chains in (("3j9m", ("AT", "AN")), ("7qi4", ("AT", "AN", "AM")), ("3jd5", ()), ("6ywe", ("j","UU"))):
        mappings = get(base + "mappings/uniprot/" + pdb).json()[pdb]["UniProt"]
        for acc, data in mappings.items():
            for chain in sorted({hit["chain_id"] for hit in data["mappings"]}):
                if chain in chains or (pdb == "3jd5" and acc == "P82669"):
                    print("PDBe", pdb.upper(), chain, acc, data["name"], sep="\t")
    for acc in ("B3RUH0", "B3RUH1"):
        entry = get("https://rest.uniprot.org/uniprotkb/" + acc + ".json").json()
        for ref in entry["uniProtKBCrossReferences"]:
            if ref["database"] == "RefSeq":
                print("UniProt", acc, "RefSeq", ref["id"], sep="\t")
    for acc in ("A7SU42", "A7S159", "B3RUH0", "B3RUH1"):
        url = "https://www.ebi.ac.uk/QuickGO/services/annotation/search?geneProductId=" + acc + "&goId=GO:0005763&goUsage=exact"
        result = get(url).json()
        for row in result["results"]:
            if row["goEvidence"] == "IBA":
                donors = sorted(x["db"] + ":" + x["id"] for group in row["withFrom"] for x in group["connectedXrefs"])
                print("QuickGO", acc, row["goId"], row["goEvidence"], "|".join(donors), sep="\t")


if __name__ == "__main__":
    main()
