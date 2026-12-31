"""Extract LMBRD2-specific observations from the published cell-surface tables,
the HPA immunocytochemistry record, deposited receptor constructs, and the SL mapping.

Run with Python 3, openpyxl, and Beautiful Soup: python sources.py > sources.tsv
The published spreadsheets are read in memory.
"""
import csv
import sys
from io import BytesIO
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from openpyxl import load_workbook

ACCESSION = "Q68DH5"
ATLAS = "https://wollscheidlab.org/CSPA/data/"
HPA = "https://www.proteinatlas.org/ENSG00000164187.xml"
SL2GO = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"


def fetch(url):
    with urlopen(Request(url, headers={"User-Agent": "ai-gene-review/LMBRD2"}), timeout=60) as response:
        return response.read()


def atlas_observations():
    url = ATLAS + "S1_File.xlsx"
    workbook = load_workbook(BytesIO(fetch(url)), read_only=True, data_only=True)
    for i, row in enumerate(workbook["Table_A"].values, 1):
        if row[0] == "Human" and row[2] == ACCESSION:
            yield url, f"Table_A row {i}", (
                f"{row[2]} | {row[0]} | {row[1]} | protein probability {row[8]} | unique peptides {row[9]}"
            )
    workbook.close()

    url = ATLAS + "S2_File.xlsx"
    workbook = load_workbook(BytesIO(fetch(url)), read_only=True, data_only=True)
    for i, row in enumerate(workbook["Table A"].values, 1):
        if row[0] == "Human" and row[1] == ACCESSION:
            yield url, f"Table A row {i}", (
                f"{row[1]} | {row[7]} | CSPA category {row[2]} | detected in {row[9]} human cell types"
            )
    for i, row in enumerate(workbook["Table_C"].values, 1):
        if row[0] == "Human" and row[1] == ACCESSION:
            yield url, f"Table_C row {i}", (
                f"{row[1]} | {row[0]} | {row[4]} | peptide probability {row[6]}"
            )
    workbook.close()


def hpa_observations():
    entry = ElementTree.fromstring(fetch(HPA)).find("entry")
    assay = entry.find("cellExpression")
    yield HPA, "cellExpression", (
        f"LMBRD2 | HPA release {entry.get('version')} | {assay.findtext('summary')} | "
        f"reliability {assay.findtext('verification')}"
    )
    for antibody in entry.findall("antibody"):
        for subassay in antibody.findall("cellExpression/subAssay"):
            for sample in subassay.findall("data"):
                sites = ", ".join(f"{loc.get('GOId')} {loc.text}" for loc in sample.findall("location"))
                yield HPA, "ICC/IF", f"{antibody.get('id')} | {sample.findtext('cellLine')} | {sites}"


def receptor_constructs():
    for identifier in (96847, 96848):
        url = f"https://www.addgene.org/{identifier}/"
        soup = BeautifulSoup(fetch(url), "html.parser")
        fields = {}
        for label in soup.select("li.field > div.field-label"):
            name = label.get_text(strip=True)
            if name in ("Gene/Insert name", "Species"):
                fields[name] = label.parent.get_text(" ", strip=True).removeprefix(name).strip()
        citation = next(tag for tag in soup.select("cite") if "10.1016/j.cell.2017.03.028" in tag.get_text())
        yield url, "depositor record", (
            f"Addgene {identifier} | {fields['Gene/Insert name']} | {fields['Species']} | "
            + " ".join(citation.get_text().split())
        )


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["source", "record", "observation"])
    mapping = fetch(SL2GO).decode().splitlines()
    line, = [s for s in mapping if s.startswith("UniProtKB-SubCell:SL-0039 ") and s.endswith("GO:0005886")]
    writer.writerow([SL2GO, mapping[0].removeprefix("!version date: "), line])
    writer.writerows(atlas_observations())
    writer.writerows(hpa_observations())
    writer.writerows(receptor_constructs())


if __name__ == "__main__":
    main()
