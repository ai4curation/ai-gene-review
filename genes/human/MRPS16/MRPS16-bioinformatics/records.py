"""Retrieve individual bS16m localization, donor and Arabidopsis recipient records."""
import hashlib
import io
from xml.etree import ElementTree

import openpyxl
import requests


def get(url, **kwargs):
    response = requests.get(url, timeout=60, **kwargs)
    response.raise_for_status()
    return response


def location():
    atlas = "https://www.proteinatlas.org/ENSG00000182180"
    gene = get(atlas + ".json").json()
    for key in ("Subcellular main location", "Subcellular additional location", "Reliability (IF)"):
        val = gene[key]
        print("HPA", gene["Gene"], key, "|".join(val) if isinstance(val, list) else val, sep="\t")
    xml = ElementTree.fromstring(get(atlas + ".xml").content)
    for ab in xml.findall(".//antibody[@id]"):
        for assay in ab.findall("./cellExpression[@technology='ICC/IF']/subAssay[@subtype='human cell lines']"):
            for data in assay.findall("data"):
                print("HPA", ab.get("id"), data.findtext("cellLine"), *(n.text for n in data.findall("location")), sep="\t")
    raw = get("https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx").content
    print("PMID:34800366 Table S1 sha256", hashlib.sha256(raw).hexdigest())
    book = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
    for i, row in enumerate(book.worksheets[1].values, 1):
        if row[4] == "Q9Y3D3" and "MRPS16" in str(row[7]).split(";"):
            print("PMID:34800366 Table S1", f"sheet 2 row {i}", f"group {row[0]}", f"accessions {row[2]}",
                  f"majority {row[3]}", f"leading {row[4]}", sep="\t")


def annotations():
    cases = {"P56806": ("3702", {"GO:0003735", "GO:0015935"}, {"GO_REF:0000033"}),
             "Q02608": ("559292", {"GO:0003735", "GO:0005763"}, {"PMID:12392552"}),
             "P0A7T3": ("83333", {"GO:0003735"}, {"PMID:2461734"}),
             "P82915": ("9913", {"GO:0003735", "GO:0005763", "GO:0032543"}, {"PMID:11402041", "PMID:24799711"})}
    for acc, (taxon, terms, references) in cases.items():
        query = dict(geneProductId=acc, taxonId=taxon, limit=200)
        hits = get("https://www.ebi.ac.uk/QuickGO/services/annotation/search", params=query).json()
        assert len(hits["results"]) == hits["numberOfHits"]
        for row in sorted(hits["results"], key=lambda r: (r["goId"], r["reference"], r["goEvidence"])):
            if row["goId"] in terms and row["reference"] in references:
                entities = [v["db"]+":"+v["id"] for g in row["withFrom"] or [] for v in g["connectedXrefs"]]
                print("QuickGO", acc, row["goId"], row["goEvidence"], row["reference"], "|".join(entities) or "(none)", sep="\t")


if __name__ == "__main__":
    location()
    annotations()
