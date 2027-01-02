"""Extract the InterPro mapping, LIFEdb method, HPA assays and mouse Mamcan record."""
import csv
import re
import sys
from xml.etree import ElementTree

import requests
from bs4 import BeautifulSoup


def get(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def records():
    url = "https://current.geneontology.org/ontology/external2go/interpro2go"
    for line in get(url).text.splitlines():
        if line.startswith("InterPro:IPR000998 "):
            yield "InterPro:IPR000998", url, line

    url = "https://geneontology.org/GO_REF/0000054.html"
    html = BeautifulSoup(get(url).content, "html.parser")
    sentences = re.split(r"(?<=[.]) ", " ".join(html.get_text(" ", strip=True).split()))
    for sentence in sentences:
        if sentence.startswith(("A novel cloning technology", "GO Cellular Component terms")):
            yield "GO_REF:0000054", url, sentence

    url = "https://www.proteinatlas.org/ENSG00000165072.xml"
    entry = ElementTree.fromstring(get(url).content)
    for antibody in entry.iter("antibody"):
        for assay in antibody.findall("cellExpression[@technology='ICC/IF']/subAssay"):
            for cell in assay.findall("data"):
                locations = ", ".join(x.text for x in cell.findall("location"))
                text = f"{antibody.get('id')} | {assay.findtext('verification')} | {cell.findtext('cellLine')} | {locations}"
                yield "HPA:ENSG00000165072", url, text

    url = "https://rest.uniprot.org/uniprotkb/Q8CG85.txt"
    flatfile = get(url).text
    for comment in re.finditer(r"^CC   -!- (.+(?:\nCC       .+)*)", flatfile, re.M):
        value = re.sub(r"\nCC       ", " ", comment.group(1))
        if value.startswith(("SUBCELLULAR LOCATION:", "DEVELOPMENTAL STAGE:", "PTM:")):
            yield "UniProtKB:Q8CG85", url, value


if __name__ == "__main__":
    table = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    table.writerow(("source", "url", "source_text"))
    table.writerows(records())
