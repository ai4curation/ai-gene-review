"""Extract the mapping, homology, microscopy and comparator records used for MARVELD2."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests

OUT = Path(__file__).resolve().parent
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"


def get(url, params=None):
    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()
    return response


def records():
    url = "https://current.geneontology.org/ontology/external2go/interpro2go"
    line = next(s for s in get(url).text.splitlines() if s.startswith("InterPro:IPR008253 "))
    yield "InterPro2GO", url, line
    for identifier in ["SL-0039", "SL-0265"]:
        url = f"https://rest.uniprot.org/locations/{identifier}"
        record = get(url).json()
        for term in record["geneOntologies"]:
            yield "UniProt location mapping", url, f"{identifier} {record['name']} > {term['goId']} {term['name']}"

    url = "https://rest.ensembl.org/homology/symbol/homo_sapiens/MARVELD2"
    response = get(url, {"target_species": "mus_musculus", "type": "orthologues", "sequence": "none", "content-type": "application/json"})
    for homology in response.json()["data"][0]["homologies"]:
        human, mouse = homology["source"], homology["target"]
        yield "Ensembl Compara", response.url, " ".join([human["species"], human["protein_id"], homology["type"], mouse["species"], mouse["protein_id"]])

    url = "https://www.proteinatlas.org/ENSG00000152939.xml"
    entry = ElementTree.fromstring(get(url).content).find("entry")
    gene = entry.find("cellExpression")
    yield "HPA gene summary", url, f"{gene.findtext('summary')} Gene-level ICC/IF reliability: {gene.findtext('verification')}."
    for antibody in entry.findall("antibody"):
        for assay in antibody.findall("cellExpression"):
            for image in assay.findall(".//image"):
                if image.get("description"):
                    yield "HPA ICC/IF", url, f"{antibody.get('id')} | {image.get('description')}"


def comparisons():
    groups = {
        "GO:1904274": {"MARVELD2": "Q8N4S9", "LSR": "Q86X29", "ILDR1": "Q86SU0", "OCLN": "Q16625"},
        "GO:0005198": {"MARVELD2": "Q8N4S9", "OCLN": "Q16625", "MARVELD3": "Q96A59", "CLDN1": "O95832", "CLDN15": "P56746"},
    }
    for term, group in groups.items():
        for gene, accession in group.items():
            for usage in ["exact", "descendants"]:
                response = get(QUICKGO, {"geneProductId": accession, "taxonId": 9606, "goId": term, "goUsage": usage, "limit": 100})
                result = response.json()
                observed = sorted({f"{hit['goId']} {hit['goEvidence']}" for hit in result['results']})
                yield term, gene, accession, usage, result["numberOfHits"], " | ".join(observed), response.url


def write(name, fields, rows):
    with (OUT / name).open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)


if __name__ == "__main__":
    write("records.tsv", ["source", "url", "record"], records())
    write("comparators.tsv", ["go_id", "gene", "accession", "usage", "hits", "terms_and_evidence", "url"], comparisons())
