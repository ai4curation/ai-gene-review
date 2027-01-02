"""Extract the rule inputs and mappings underlying the human MAN2B2 electronic annotations."""
import csv
from pathlib import Path

import requests

ACCESSION = "Q9Y2E5"
MAPPINGS = {
    "interpro2go": {
        "InterPro:IPR000602", "InterPro:IPR011682", "InterPro:IPR015341",
        "InterPro:IPR037094", "InterPro:IPR011013", "InterPro:IPR011330",
    },
    "ec2go": {"EC:3.2.1.24"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:SL-0243"},
}
DATABASES = {"InterPro id": "InterPro", "PANTHER id": "PANTHER", "FunFam id": "FunFam"}


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def mapping_rows():
    for table, keys in MAPPINGS.items():
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        lines = [line for line in get(url).text.splitlines() if line.split(" ", 1)[0] in keys]
        if {line.split(" ", 1)[0] for line in lines} != keys:
            raise ValueError(f"Missing MAN2B2 mapping in {table}")
        for line in lines:
            yield table, line, url


def condition_matches(condition, entry):
    if condition["type"] == "taxon":
        present = set(entry["organism"]["lineage"]) | {entry["organism"]["scientificName"]}
    else:
        database = DATABASES[condition["type"]]
        present = {xref["id"] for xref in entry["uniProtKBCrossReferences"] if xref["database"] == database}
    candidates = {item["value"] for item in condition["conditionValues"]}
    return bool(present & candidates) != condition["isNegative"]


def rule_rows():
    entry = get(f"https://rest.uniprot.org/uniprotkb/{ACCESSION}.json").json()
    for identifier in ("ARBA00026777",):
        url = f"https://rest.uniprot.org/arba/{identifier}.json"
        rule = get(url).json()
        for group in rule["mainRule"]["conditionSets"]:
            conditions = group["conditions"]
            if all(condition_matches(condition, entry) for condition in conditions):
                fields = []
                for condition in conditions:
                    values = " or ".join(item["value"] for item in condition["conditionValues"])
                    operator = "excludes" if condition["isNegative"] else "matches"
                    fields.append(f"{condition['type']} {operator} {values}")
                yield "ARBA matched inputs", f"{ACCESSION} | {identifier} | " + " AND ".join(fields), url


if __name__ == "__main__":
    rows = [*mapping_rows(), *rule_rows()]
    with Path(__file__).with_name("mappings.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "url"))
        writer.writerows(rows)
