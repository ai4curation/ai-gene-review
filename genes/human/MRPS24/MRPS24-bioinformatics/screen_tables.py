"""Extract published MRPS24 screen calls and resolve the Baltz accession group."""
import argparse
import hashlib
from pathlib import Path

import requests
import xlrd


def inspect(path, article, sheet, key, columns):
    data = path.read_bytes()
    table = xlrd.open_workbook(file_contents=data).sheet_by_name(sheet)
    hits = [i for i in range(table.nrows) if key in [str(v).strip() for v in table.row_values(i)]]
    if len(hits) != 1:
        raise ValueError(f"{sheet}: expected one row for {key}, found {hits}")
    i=hits[0]
    print(article, sheet, f"row {i+1}", *(str(table.cell_value(i,j)).strip() for j in columns), sep="\t")
    print(article, "workbook sha256", hashlib.sha256(data).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("castello", type=Path, help="Original PMID:22658674 Table S1 (.xls)")
    parser.add_argument("baltz", type=Path, help="Original PMID:22681889 Table S1 (.xls)")
    args = parser.parse_args()
    inspect(args.castello,"PMID:22658674","HeLa mRNA interactome.txt","ENSG00000062582",(0,1,2,3,4,7))
    inspect(args.baltz,"PMID:22681889","identified proteins","MRPS24",(0,1,3,4,5))
    for acc in ("Q96EL2","A4D1U9"):
        response = requests.get(f"https://rest.uniprot.org/uniprotkb/{acc}.json",timeout=30)
        response.raise_for_status()
        data = response.json()
        print(acc, data["primaryAccession"], data["genes"][0]["geneName"]["value"], sep="\t")
    response = requests.get("https://rest.uniprot.org/unisave/A6NI76",params={"format":"txt","versions":27},timeout=30)
    response.raise_for_status()
    for line in response.text.splitlines():
        if line.startswith(("AC   ","GN   ","DR   Ensembl;")):
            print("A6NI76 v27",line,sep="\t")


if __name__ == "__main__":
    main()
