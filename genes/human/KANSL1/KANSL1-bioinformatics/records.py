"""Recover GO source mappings, ARBA inputs and the KANSL1 Atlas localization record."""
from pathlib import Path
import csv
import xml.etree.ElementTree as ET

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


def atlas_rows():
    url = "https://www.proteinatlas.org/ENSG00000120071.xml"
    entry = ET.fromstring(fetch(url).content).find("entry")
    if entry is None or entry.findtext("name") != "KANSL1":
        raise ValueError("Unexpected Atlas gene record")
    assay = "cellExpression[@technology='ICC/IF']"
    summary = entry.find(assay)
    if summary is None:
        raise ValueError("Missing Atlas ICC/IF summary")
    grade = summary.findtext("verification[@type='reliability']")
    yield f"HPA ICC/IF (gene reliability: {grade})", url, summary.findtext("summary")
    for antibody in entry.findall("antibody"):
        for human in antibody.findall(f"{assay}/subAssay[@type='human']"):
            source = f"HPA ICC/IF {antibody.attrib['id']}"
            for image in human.findall("image[@description]"):
                yield source, url, image.attrib["description"]
            for data in human.findall("data"):
                for location in data.findall("location"):
                    yield source, url, f"{data.findtext('cellLine')} | {location.attrib['GOId']} | {location.text}"


if __name__ == "__main__":
    rows = [*mapping_rows(), *rule_rows(), *atlas_rows()]
    with (HERE / "records.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "url", "record"))
        writer.writerows(rows)
