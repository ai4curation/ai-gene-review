"""Collect MPZL2 mapping records, pair-specific IntAct assays and QuickGO comparisons."""
import csv
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree

import requests
from openpyxl import load_workbook

OUT = Path(__file__).resolve().parent
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services"
COMPARATORS = {"MPZL2": "O60487", "F11R": "Q9Y624", "CADM1": "Q9BY67",
               "NCAM1": "P13591", "CDH1": "P12830", "DSCAM": "O60469",
               "CLDN3": "O15551"}
TERMS = ("GO:0098632", "GO:0005911")


def get(url, params=None):
    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()
    return response


def mappings():
    url = "https://current.geneontology.org/ontology/external2go/interpro2go"
    yield url, next(line for line in get(url).text.splitlines() if
                    line.startswith("InterPro:IPR000920 ") and line.endswith("GO:0016020"))
    url = "https://rest.uniprot.org/locations/SL-0162"
    record = get(url).json()
    for term in record["geneOntologies"]:
        yield url, f"{record['id']} {record['name']} > {term['goId']} {term['name']}"


def interactions():
    endpoint = "https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/"
    response = get(endpoint + "id:O60487 AND id:Q6UWV2", {"format": "tab25"})
    for row in sorted(csv.reader(response.text.splitlines(), delimiter="\t")):
        if {row[0], row[1]} != {"uniprotkb:O60487", "uniprotkb:Q6UWV2"}:
            continue
        yield row[0], row[1], row[6], row[8], row[9], row[10], row[11], row[13]


def microscopy():
    url = "https://www.proteinatlas.org/ENSG00000149573.xml"
    record = ElementTree.fromstring(get(url).content).find("entry")
    summary = record.find("cellExpression")
    yield url, "Gene summary", summary.findtext("verification"), summary.findtext("summary")
    for antibody in record.findall("antibody"):
        for image in antibody.findall("cellExpression//image"):
            if image.get("description"):
                yield url, antibody.get("id"), "", image.get("description")


def ectodomain_screen():
    url = "https://s3.amazonaws.com/pmc-oa-opendata/PMC7440162.1/mmc4.xlsx"
    workbook = load_workbook(BytesIO(get(url).content), read_only=True, data_only=True)
    sheet = workbook.active
    rows = iter(sheet.values)
    header = next(rows)
    keys = ("Prey_Gene_Name", "Bait_Gene_Name", "Prey-Bait_FoldOverBackground_Average",
            "Binding_BothOrientations", "PPI Status")
    for number, row in enumerate(rows, 2):
        entry = dict(zip(header, row))
        if {entry[keys[0]], entry[keys[1]]} == {"MPZL2", "MPZL3"}:
            yield url, sheet.title.strip(), number, *(entry[key] for key in keys)
    workbook.close()


def comparisons():
    for term in TERMS:
        for name, accession in COMPARATORS.items():
            for usage in ("exact", "descendants"):
                response = get(QUICKGO + "/annotation/search", {
                    "geneProductId": accession, "taxonId": "9606", "goId": term,
                    "goUsage": usage, "limit": 200,
                })
                data = response.json()
                pairs = {hit["goId"] + " " + hit["goEvidence"] for hit in data["results"]}
                yield term, name, accession, usage, data["numberOfHits"], " | ".join(sorted(pairs)), response.url


def parents():
    for term in TERMS:
        response = get(QUICKGO + "/ontology/go/terms/" + term + "/ancestors",
                       {"relations": "is_a,part_of"})
        result = response.json()["results"][0]
        yield term, result["name"], "|".join(sorted(result["ancestors"])), response.url


def write(name, header, rows):
    with (OUT / name).open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE,
                            quotechar=None)
        writer.writerow(header)
        writer.writerows(rows)


if __name__ == "__main__":
    write("mappings.tsv", ("source", "mapping"), mappings())
    write("intact.tsv", ("protein_A", "protein_B", "method", "publication", "species_A",
                        "species_B", "interaction_type", "interaction_id"), interactions())
    write("microscopy.tsv", ("source", "record", "gene_reliability", "observation"), microscopy())
    write("screen.tsv", ("source", "table", "row", "prey", "bait", "mean_fold_over_background",
                         "both_orientations", "status"), ectodomain_screen())
    write("comparators.tsv", ("term", "gene", "accession", "usage", "hits", "term_evidence",
                             "query"), comparisons())
    write("parents.tsv", ("term", "label", "ancestors_including_self", "query"), parents())
