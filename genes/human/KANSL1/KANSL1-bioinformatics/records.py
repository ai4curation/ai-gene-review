"""Recover the GO source mappings and accession-specific inputs to ARBA00027022."""
from pathlib import Path
import csv

import requests

HERE = Path(__file__).resolve().parent
RULE = "https://rest.uniprot.org/arba/ARBA00027022.json"
TABLES = {
    "interpro2go": {"InterPro:IPR026180"},
    "uniprotkb_sl2go": {"UniProtKB-SubCell:" + sl for sl in ("SL-0448", "SL-0191", "SL-0173")},
}
DATABASES = {"InterPro id": "InterPro", "PANTHER id": "PANTHER", "FunFam id": "FunFam"}


def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def mapping_rows():
    for table, identifiers in TABLES.items():
        url = f"https://current.geneontology.org/ontology/external2go/{table}"
        lines = [line for line in fetch(url).text.splitlines() if line.split(" ", 1)[0] in identifiers]
        if {line.split()[0] for line in lines} != identifiers:
            raise ValueError(f"Missing mapping in {table}")
        for line in lines:
            yield table, url, line


def match_condition(condition, entry):
    kind = condition["type"]
    if kind == "taxon":
        available = set(entry["organism"]["lineage"]) | {entry["organism"]["scientificName"]}
    else:
        available = {ref["id"] for ref in entry["uniProtKBCrossReferences"] if ref["database"] == DATABASES[kind]}
    choices = {value["value"] for value in condition["conditionValues"]}
    return bool(choices & available) != condition["isNegative"]


def rule_rows():
    rule = fetch(RULE).json()
    for accession in ("Q7Z3B3", "A0AUZ9"):
        url = f"https://rest.uniprot.org/uniprotkb/{accession}.json"
        entry = fetch(url).json()
        for alternative in rule["mainRule"]["conditionSets"]:
            conditions = alternative["conditions"]
            if all(match_condition(cond, entry) for cond in conditions):
                inputs = []
                for cond in conditions:
                    values = " or ".join(v["value"] for v in cond["conditionValues"])
                    inputs.append(f"{cond['type']} {'excludes' if cond['isNegative'] else 'matches'} {values}")
                yield "ARBA conditions", RULE, f"{accession} | ARBA00027022 | " + " AND ".join(inputs)
        for db in ("InterPro", "PANTHER"):
            for ref in entry["uniProtKBCrossReferences"]:
                if ref["database"] == db:
                    yield "UniProtKB", url, f"{accession} | {db} | {ref['id']}"


if __name__ == "__main__":
    rows = [*mapping_rows(), *rule_rows()]
    with (HERE / "records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "url", "record"))
        writer.writerows(rows)
