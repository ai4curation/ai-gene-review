"""Extract the two mapping records, HPA staining and the identity of Caco-2/BBE."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def mappings():
    records = {"interpro2go": "InterPro:IPR000998", "uniprotkb_sl2go": "UniProtKB-SubCell:SL-0162"}
    for table, identifier in records.items():
        url = "https://current.geneontology.org/ontology/external2go/" + table
        line, = (line for line in get(url).text.splitlines()
                 if line.startswith(identifier + " ") and line.endswith("; GO:0016020"))
        yield table, identifier, line, url


def atlas():
    url = "https://www.proteinatlas.org/ENSG00000177943.xml"
    root = ElementTree.fromstring(get(url).content)
    for antibody in root.findall(".//antibody[@id]"):
        for assay in antibody.findall("cellExpression[@technology='ICC/IF']/subAssay"):
            antibody_id = antibody.attrib["id"]
            grade = assay.findtext("verification")
            for cell in assay.findall("data"):
                locations = [loc.text for loc in cell.findall("location")]
                if locations:
                    parts = [antibody_id, grade, cell.findtext("cellLine"), ", ".join(locations)]
                    yield "HPA ICC/IF", antibody_id, " | ".join(parts), url


def cellosaurus():
    url = "https://api.cellosaurus.org/cell-line/CVCL_1096"
    data = requests.get(url, params={"format": "json"}, timeout=30)
    data.raise_for_status()
    line, = data.json()["Cellosaurus"]["cell-line-list"]
    name = next(x["value"] for x in line["name-list"] if x["type"] == "identifier")
    identifier = next(x["value"] for x in line["accession-list"] if x["type"] == "primary")
    synonym = next(x["value"] for x in line["name-list"] if x["value"] == "Caco2BBE")
    species, = line["species-list"]
    yield "Cellosaurus", identifier, f"{identifier} | {name} | {synonym} | {species['label']}", data.url


if __name__ == "__main__":
    with Path(__file__).with_name("sources.tsv").open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "evidence", "url"))
        writer.writerows([*mappings(), *atlas(), *cellosaurus()])
