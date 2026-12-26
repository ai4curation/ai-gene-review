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
    for mapping, prefix in (("interpro2go", "InterPro:IPR019520 "), ("interpro2go", "InterPro:IPR023611 "), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0173 ")):
        for line in get(base + mapping).text.splitlines():
            if line.startswith(prefix):
                print(line)
    hpa = get("https://www.proteinatlas.org/ENSG00000181610.json").json()
    print("HPA", hpa["Gene"], hpa["Subcellular main location"], hpa["Subcellular additional location"], hpa["Reliability (IF)"], sep="\t")
    worksheet = get("https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx").content
    book = openpyxl.load_workbook(io.BytesIO(worksheet), read_only=True, data_only=True)
    print("PMID:34800366 Table S1 mmc2.xlsx sha256", hashlib.sha256(worksheet).hexdigest())
    for number, row in enumerate(book.worksheets[1].values, 1):
        if row[4] == "Q9Y3D9" and "MRPS23" in str(row[7]).split(";"):
            print(f"PMID:34800366 Table S1 worksheet 2 row {number}", f"group {row[0]}",
                  f"accessions {row[2]}", f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    base = "https://www.ebi.ac.uk/pdbe/api/"
    for pdb, chains in (("3j9m", ("AS", "AB")), ("7qi4", ("AS", "AB")), ("3jd5", ())):
        mappings = get(base + "mappings/uniprot/" + pdb).json()[pdb]["UniProt"]
        for acc, data in mappings.items():
            for chain in sorted({hit["chain_id"] for hit in data["mappings"]}):
                if chain in chains or (pdb == "3jd5" and acc == "Q2NL27"):
                    print("PDBe", pdb.upper(), chain, acc, data["name"], sep="\t")
    interpro = get("https://www.ebi.ac.uk/interpro/api/entry/interpro/IPR023611/").json()["metadata"]
    for entry in interpro["description"]:
        print("InterPro", "IPR023611", entry["text"], sep="\t")
    for acc in ("O42911", "Q5AQ57", "Q6CAD1", "Q2NL27", "A0A3Q1M7M3"):
        entry = get("https://rest.uniprot.org/uniprotkb/" + acc + ".json").json()
        for ref in entry["uniProtKBCrossReferences"]:
            if ref["database"] in ("GeneID", "PANTHER", "PomBase"):
                print("UniProt", acc, ref["database"], ref["id"], sep="\t")


if __name__ == "__main__":
    main()
