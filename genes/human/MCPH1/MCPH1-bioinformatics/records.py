"""Regenerate the source rows and QuickGO comparator counts used for human MCPH1."""
import csv
from pathlib import Path

import requests


def annotations(term, accession=None):
    url = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"
    params = {"goId": term, "goUsage": "descendants", "limit": 1}
    if accession:
        params["geneProductId"] = accession
    response = requests.get(url, params=params, headers={"Accept": "application/json"}, timeout=60)
    response.raise_for_status()
    return response.json()["numberOfHits"], response.url


def record_rows():
    for name, identifier in [("interpro2go", "InterPro:IPR029504"), ("uniprotkb_sl2go", "UniProtKB-SubCell:SL-0048")]:
        url = f"https://current.geneontology.org/ontology/external2go/{name}"
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        matches = [line for line in response.text.splitlines() if line.startswith(identifier + " ")]
        if not matches:
            raise ValueError(f"No mapping for {identifier} in {url}")
        for line in matches:
            yield name, identifier, line, url
    url = "https://reactome.org/ContentService/data/query/R-HSA-2429719"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    event = response.json()
    for item in event["input"]:
        if item["name"][0] == "MCPH1":
            for compartment in event["compartment"]:
                row = f"{item['stIdVersion']} {item['displayName']}, {item['speciesName']}; event compartment GO:{compartment['accession']} {compartment['displayName']}"
                yield "Reactome input", event["stIdVersion"], row, url
    rule_url = "https://rest.uniprot.org/arba/ARBA00028334.json"
    uniprot_url = "https://rest.uniprot.org/uniprotkb/Q8NEM0.json"
    rule = requests.get(rule_url, timeout=60)
    rule.raise_for_status()
    protein = requests.get(uniprot_url, timeout=60)
    protein.raise_for_status()
    funfams = {item["id"] for item in protein.json()["uniProtKBCrossReferences"] if item["database"] == "FunFam"}
    for group in rule.json()["mainRule"]["conditionSets"]:
        conditions = group["conditions"]
        if not all(item["type"] == "FunFam id" and not item["isNegative"] for item in conditions):
            continue
        sets = [{value["value"] for value in item["conditionValues"]} for item in conditions]
        if sets and all(funfams & values for values in sets):
            inputs = " AND ".join(" OR ".join(sorted(funfams & values)) for values in sets)
            yield "ARBA rule condition", "ARBA00028334", f"Matched Q8NEM0 FunFam inputs: {inputs}", rule_url
    for term, controls in [
        ("GO:0140173", ["Q14676", "Q7TT79", "E1JH39", "P87074"]),
        ("GO:1905213", ["Q7TT79", "E1JH39", "Q01105", "O60264", "Q9UIG0"]),
    ]:
        for accession in [*controls, None]:
            count, url = annotations(term, accession)
            label = accession or "all gene products"
            yield "QuickGO comparator", term, f"{term}, descendants included, {label}: {count} annotation rows", url


if __name__ == "__main__":
    rows = list(record_rows())
    with Path(__file__).with_name("records.tsv").open("w", newline="") as handle:
        writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
        writer.writerow(["source", "record", "evidence", "url"])
        writer.writerows(rows)
