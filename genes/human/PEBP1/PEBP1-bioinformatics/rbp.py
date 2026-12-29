"""Select the PEBP1 result for HeLa RNA interactome capture from the RBPbase workbook."""

from io import BytesIO
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import requests

url = "https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx"
ns = {"ss": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}


def cell_values(row, shared):
    values = {}
    for cell in row:
        value = cell.findtext("ss:v", namespaces=ns)
        inline = cell.find("ss:is", ns)
        if inline is not None:
            value = "".join(inline.itertext())
        if value is None:
            continue
        column = "".join(filter(str.isalpha, cell.attrib["r"]))
        values[column] = shared[int(value)] if cell.get("t") == "s" else value
    return values


response = requests.get(url, timeout=90)
response.raise_for_status()
with ZipFile(BytesIO(response.content)) as workbook:
    strings = "xl/sharedStrings.xml"
    shared = (
        ["".join(x.itertext()) for x in ET.fromstring(workbook.read(strings))]
        if strings in workbook.namelist()
        else []
    )
    sheet = "xl/worksheets/sheet1.xml"
    with workbook.open(sheet) as stream:
        for _, row in ET.iterparse(stream, events=["end"]):
            if row.tag != "{%s}row" % ns["ss"]:
                continue
            cells = cell_values(row, shared)
            if row.attrib["r"] == "1":
                header = cells
                assay = next(
                    col for col, name in header.items() if "RBPBASE000000009.1" in name
                )
            if "PEBP1" in cells.values():
                print(
                    "RBPbase",
                    sheet,
                    row.attrib["r"],
                    "PEBP1",
                    header[assay].replace("\n", " "),
                    cells[assay],
                    sep="\t",
                )
                break
            row.clear()
        else:
            raise ValueError("PEBP1 missing from the human RBPbase worksheet")
