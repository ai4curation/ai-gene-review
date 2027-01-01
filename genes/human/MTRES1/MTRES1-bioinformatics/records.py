"""Print the Reactome entity paths and the mouse experimental GO annotation."""
import csv
import sys
import requests


def get_json(url, **params):
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=30)
    response.raise_for_status()
    return response.json()


def reactome(identifier):
    return get_json("https://reactome.org/ContentService/data/query/" + identifier)


def entity_fields(record):
    return record["stId"], record["displayName"]


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    complex_id = "R-HSA-9937405"
    protein_id = "R-HSA-9937417"
    subunits = reactome(complex_id)["hasComponent"]
    protein = next(subunit for subunit in subunits if subunit["stId"] == protein_id)
    accession = reactome(protein_id)["referenceEntity"]["identifier"]
    for event, direction in [("R-HSA-9937374", "output"), ("R-HSA-9937403", "input")]:
        entities = reactome(event)[direction]
        complex_record = next(entity for entity in entities if entity["stId"] == complex_id)
        writer.writerow(["Reactome", event, direction, *entity_fields(complex_record), *entity_fields(protein), accession])
    data = get_json("https://www.ebi.ac.uk/QuickGO/services/annotation/search",
                    geneProductId="Q9CQF4", goId="GO:0005739", goUsage="exact", limit=100)
    matches = {(row["geneProductId"], row["goId"], row["goEvidence"], row["reference"])
               for row in data["results"] if row["reference"] == "PMID:18614015"}
    if not matches:
        raise ValueError("Mouse mitochondrial compendium annotation missing")
    for row in sorted(matches):
        writer.writerow(["QuickGO", *row])


if __name__ == "__main__":
    main()
