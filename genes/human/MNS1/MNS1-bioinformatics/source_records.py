"""Extract published HPA image captions, IntAct records and PDBe entity assignments."""
import csv
import json
from pathlib import Path
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
HPA = "https://www.proteinatlas.org/ENSG00000138587.xml"
INTACT = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/id%3AQ8NEH6"
PDBE = "https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/"
ACCESSIONS = {"7ung": "Q8NEH6", "8j07": "Q8NEH6", "7rro": "Q2KIQ2",
              "6u42": "A0A2K3CRG7", "8glv": "A0A2K3CRG7"}


def get(url, **kwargs):
    response = requests.get(url, timeout=90, **kwargs)
    response.raise_for_status()
    return response


def atlas():
    root = ElementTree.fromstring(get(HPA).content)
    entry = root.find("entry")
    summary = entry.find("cellExpression")
    page = "https://www.proteinatlas.org/ENSG00000138587-MNS1/subcellular"
    html = BeautifulSoup(get(page).content, "html.parser")
    location_grade = html.select_one("td.main_location > p")
    if location_grade is None:
        raise ValueError("Could not find the published HPA location-specific reliability statement")
    with (HERE / "hpa.txt").open("w") as out:
        print(HPA, summary.findtext("summary"), summary.findtext("verification"), sep="\n", file=out)
        print(page, location_grade.get_text(strip=True), sep="\n", file=out)
        for antibody in entry.findall("antibody"):
            for assay in antibody.findall(".//subAssay"):
                for image in assay.findall("./image[@description]"):
                    print(antibody.get("id"), assay.get("subtype"), image.get("description"),
                          image.findtext("imageUrl"), sep="\n", file=out)


def interactions():
    response = get(INTACT, params={"format": "tab25", "firstResult": 0, "maxResults": 1000})
    with (HERE / "interactions.tsv").open("w") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("transcribed_interactor_A", "transcribed_interactor_B",
                         "transcribed_detection_method", "transcribed_reference",
                         "transcribed_interaction_ID"))
        records = csv.reader(response.text.splitlines(), delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = {(r[0], r[1], r[6], r[8], r[13]) for r in records if len(r) >= 15}
        writer.writerows(sorted(rows))


def structures():
    records = []
    for pdb, accession in ACCESSIONS.items():
        entities = get(PDBE + pdb).json()[pdb]
        accession_map = get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + pdb).json()
        mapping = accession_map[pdb]["UniProt"][accession]
        ids = {str(m["entity_id"]) for m in mapping["mappings"]}
        for entity in entities:
            if str(entity["entity_id"]) in ids:
                fields = ("entity_id", "molecule_name", "molecule_type", "in_chains", "source")
                url = f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb}/{entity['entity_id']}"
                deposited = get(url).json()["rcsb_polymer_entity"]["pdbx_description"]
                records.append({"pdb": pdb, "accession": accession,
                                "pdbx_description": deposited,
                                "entity": {key: entity[key] for key in fields}})
    (HERE / "structures.json").write_text(json.dumps(records, indent=2) + "\n")


if __name__ == "__main__":
    atlas()
    interactions()
    structures()
