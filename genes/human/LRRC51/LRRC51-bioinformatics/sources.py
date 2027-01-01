"""Extract LRRC51 measurements from PMID:39743588 and the UniProt location mapping.

Run this script with Python and requests. The supplement URLs are those of the
published workbooks. Identify proteins by accession even where the authors call
the gene LRTOMT. Use XML to read both strict and transitional OOXML workbooks.
"""
from hashlib import sha256
from io import BytesIO
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import requests

BASE = ("https://media.springernature.com/full/springer-static/esm/"
        "art%3A10.1038%2Fs41586-024-08337-5/MediaObjects/")
PMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11779644/fullTextXML"
MAPPING = "https://current.geneontology.org/ontology/external2go/uniprotkb_sl2go"


def fetch(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response.content


def sheet_rows(workbook, sheet_name):
    strings = ["".join(si.itertext()) for si in
               ET.fromstring(workbook.read("xl/sharedStrings.xml"))]
    sheets = ET.fromstring(workbook.read("xl/workbook.xml")).find("{*}sheets")
    sheet = next(s for s in sheets if s.attrib["name"] == sheet_name)
    rid = next(v for k, v in sheet.attrib.items() if k.endswith("}id"))
    links = ET.fromstring(workbook.read("xl/_rels/workbook.xml.rels"))
    target = next(r.attrib["Target"] for r in links if r.attrib["Id"] == rid)
    data = ET.fromstring(workbook.read("xl/" + target)).find("{*}sheetData")
    result = {}
    for row in data:
        values = {}
        for cell in row:
            value = cell.findtext("{*}v")
            if value is None:
                continue
            col = cell.attrib["r"].rstrip("0123456789")
            values[col] = strings[int(value)] if cell.get("t") == "s" else value
        result[int(row.attrib["r"])] = values
    return result


def rows_with_value(rows, column, text):
    return [(n, r) for n, r in rows.items() if r.get(column) == text]


def extract():
    for number in (4, 5):
        filename = f"41586_2024_8337_MOESM{number}_ESM.xlsx"
        data = fetch(BASE + filename)
        print(f"PMID:39743588 | {filename} | sha256 {sha256(data).hexdigest()}")
        with ZipFile(BytesIO(data)) as book:
            if number == 4:
                for name in ("Human_oviduct", "Human_respiratory"):
                    rows = sheet_rows(book, name)
                    [(i, row)] = rows_with_value(rows, "A", "Q96E66|LRC51_HUMAN")
                    values = " | ".join(f"{rows[1][c]}={row[c]}" for c in "ABDE")
                    print(f"PMID:39743588 | Supplementary Table 4 | {name} | row {i} | {values}")
            else:
                rows = sheet_rows(book, "Summary of new proteins")
                [(i, row)] = rows_with_value(rows, "C", "Q96E66")
                print(f"PMID:39743588 | Supplementary Table 6 | row {i} | "
                      f"{row['A']} | {row['B']} | human {row['C']} | bovine {row['D']}")
                for c in ("I", "M", "O"):
                    print(f"PMID:39743588 | Supplementary Table 6 | "
                          f"{rows[2][c].strip()} | {rows[3][c].strip()} | "
                          f"{c}{i}={row[c]}")
    root = ET.fromstring(fetch(PMC))
    fig = next(f for f in root.iter("fig")
               if f.findtext("label", "").rstrip(".") == "Extended Data Fig. 4")
    legend = " ".join("".join(fig.find("caption").itertext()).split())
    start = legend.index("(e) LRRC51") + len("(e) ")
    end = legend.index("(left panel).", start) + len("(left panel).")
    print("PMID:39743588 | Extended Data Fig. 4e | " + legend[start:end])
    mapping = fetch(MAPPING).decode()
    for line in mapping.splitlines():
        if line.startswith("UniProtKB-SubCell:SL-0086 "):
            print(line)


if __name__ == "__main__":
    extract()
