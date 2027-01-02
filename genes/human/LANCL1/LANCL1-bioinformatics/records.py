"""Extract the mapping and orthology records used for human LANCL1.

Run from the repository root, with the LANCL family PAINT export present.
"""
import csv
from pathlib import Path

import requests


base = "https://current.geneontology.org/ontology/external2go/"
def read_url(url, params=None):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=50)
    response.raise_for_status()
    return response


def write_mapping(filename, prefixes):
    for line in read_url(base + filename).text.splitlines():
        if any(line.startswith(prefix) for prefix in prefixes):
            print(line)


write_mapping("interpro2go", ("InterPro:IPR012341 ", "InterPro:IPR007822 "))
write_mapping("uniprotkb_sl2go", ("UniProtKB-SubCell:SL-0086 ",))
write_mapping("ec2go", ("EC:2.5.1.18 ",))
write_mapping("rhea2go", ("RHEA:16437 ", "RHEA:51220 ", "RHEA:16437\t", "RHEA:51220\t"))

path = Path("interpro/panther/PTHR12736/PTHR12736-paint.tsv")
for row in csv.DictReader(path.open(), delimiter="\t"):
    if row["node"] == "PTN002653558" and row["evidence"] == "IBD":
        print("PAINT 19.0 | " + " | ".join(row[x] for x in ("family", "node", "go_id", "evidence", "seeds", "date")))
url = "https://rest.ensembl.org/homology/symbol/homo_sapiens/LANCL1?target_species=mus_musculus;type=orthologues;content-type=application/json"
result = read_url(url).json()
for record in result["data"][0]["homologies"]:
    print("Ensembl Compara | " + " | ".join([record["source"]["id"], record["source"]["protein_id"], record["target"]["id"], record["target"]["protein_id"], record["type"]]))
