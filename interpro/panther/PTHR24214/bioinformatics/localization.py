"""Extract antibody-level HPA observations and the UniProt location-to-GO mappings used in GOA."""
import csv
from pathlib import Path
import sys
from xml.etree import ElementTree

import requests

folder = Path(__file__).resolve().parents[4] / "genes" / "human"
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["source", "id", "field", "sample", "observation", "GO", "interpretation from source"])
session = requests.Session()
for gene, ensembl in [("PDLIM3", "ENSG00000154553"), ("PDLIM7", "ENSG00000196923")]:
    response = session.get(f"https://www.proteinatlas.org/{ensembl}.xml", timeout=30)
    response.raise_for_status()
    root = ElementTree.fromstring(response.content)
    for antibody in root.findall(".//antibody"):
        for assay in antibody.findall("cellExpression/subAssay"):
            if assay.get("subtype") != "human cell lines":
                continue
            verification = assay.findtext("verification")
            for observation in assay.findall("data"):
                for location in observation.findall("location"):
                    writer.writerow(["HPA", f"{gene}/{antibody.get('id')}", "ICC/IF",
                                     observation.findtext("cellLine"), location.text,
                                     location.get("GOId"), verification])
locations = set()
for gene in ["LDB3", "PDLIM3", "PDLIM7"]:
    with (folder / gene / f"{gene}-goa.tsv").open() as stream:
        for annotation in csv.DictReader(stream, delimiter="\t"):
            for entity in annotation["WITH/FROM"].split("|"):
                if entity.startswith("UniProtKB-SubCell:"):
                    locations.add(entity.split(":")[1])
for location in sorted(locations):
    response = session.get(f"https://rest.uniprot.org/locations/{location}.json", timeout=30)
    response.raise_for_status()
    entry = response.json()
    for term in entry["geneOntologies"]:
        writer.writerow(["UniProt location", location, "geneOntologies", "vocabulary mapping", entry["name"],
                         term["goId"], term["name"]])
