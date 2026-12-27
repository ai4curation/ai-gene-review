"""Print the MAIP1 records underlying proteomics, immunofluorescence and location mappings."""
from io import BytesIO
from xml.etree import ElementTree
from zipfile import ZipFile
import re
import requests

def get(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response

def emit(*fields):
    print(*fields, sep="\t")

accession = "Q8WWC4"
book = ZipFile(BytesIO(get("https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx").content))
ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
strings = ["".join(node.itertext()) for node in ElementTree.fromstring(book.read("xl/sharedStrings.xml"))]
for sheet, match_column, columns in (("sheet2", "E", "ABCEM"), ("sheet3", "B", "ABCD")):
    xml = ElementTree.fromstring(book.read(f"xl/worksheets/{sheet}.xml"))
    matches = []
    for row in xml.findall(".//x:row", ns):
        values = {}
        for cell in row.findall("x:c", ns):
            value = cell.findtext("x:v", namespaces=ns)
            if value is not None:
                col = re.sub(r"\d+", "", cell.get("r"))
                values[col] = strings[int(value)] if cell.get("t") == "s" else value
        if values.get(match_column) == accession:
            matches.append([row.get("r"), *(values[c] for c in columns)])
    record, = matches
    emit("PMID:34800366 Table S1", sheet, columns, *record)

root = ElementTree.fromstring(get("https://www.proteinatlas.org/ENSG00000162972.xml").content)
assert root.findtext("entry/name") == "MAIP1"
for assay in root.findall("entry/cellExpression"):
    if assay.find("verification") is not None:
        emit("HPA", "gene-level IF", assay.findtext("verification"))
for antibody in root.findall("entry/antibody"):
    for sample in antibody.findall("cellExpression/subAssay/data"):
        emit("HPA", antibody.get("id"), sample.findtext("cellLine"), *(loc.text for loc in sample.findall("location")))

mappings = get("https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go").text.splitlines()
mapping, = [line for line in mappings if line.startswith("UniProtKB-SubCell:SL-0170 ")]
print(mapping)
for term in ("GO:0005048", "GO:0050821", "GO:0099617", "GO:0045039", "GO:0032979", "GO:0051204"):
    data = get(f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{term}").json()["results"][0]
    emit(term, data["name"], data["definition"]["text"] if data.get("definition") else data["comment"])
