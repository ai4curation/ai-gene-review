"""Extract identifiers and bound disaccharides used to interpret the PAINT seed assays."""
import csv
from pathlib import Path

import requests


def get(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.json()


def rows():
    for acc in ("Q6IQI2", "Q98UD4"):
        record = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json")
        for gene in record["genes"]:
            names = [gene["geneName"]["value"], *(s["value"] for s in gene.get("synonyms", []))]
            yield "UniProtKB", acc, record["organism"]["scientificName"], ", ".join(names)
        for ref in record["uniProtKBCrossReferences"]:
            if ref["database"] == "PDB":
                yield "UniProtKB", acc, "PDB", ref["id"]
    for pdb in ("3wud", "1gzw"):
        base = "https://www.ebi.ac.uk/pdbe/api/pdb/entry/"
        entry = get(base + "summary/" + pdb)[pdb][0]
        yield "PDBe", pdb.upper(), "title", entry["title"]
        for component in get(base + "molecules/" + pdb)[pdb]:
            if component["molecule_type"] != "water":
                yield "PDBe", pdb.upper(), "chain " + ",".join(component["in_chains"]), " / ".join(component["molecule_name"])


if __name__ == "__main__":
    with Path(__file__).with_name("ligand_records.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "field", "value"))
        writer.writerows(rows())
