"""Extract the assayed PEBP identifiers from the authors' tables and RBPbase."""

from io import BytesIO
from hashlib import sha256

from bs4 import BeautifulSoup
from openpyxl import load_workbook
import requests
import xlrd


def download(url):
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    print("source", url, sha256(response.content).hexdigest(), sep="\t")
    return response.content


prostate = load_workbook(
    BytesIO(
        download(
            "https://www.ebi.ac.uk/biostudies/files/S-EPMC3773505/NIHMS502285-supplement-Supplemental_Table_2.xlsx"
        )
    ),
    read_only=True,
    data_only=True,
)
for number, row in enumerate(prostate["SI Table 2"].values, 1):
    if row[0] in {"Q96S96", "P30086"}:
        print("PMID:23533145", "SI Table 2", number, *row[:3], sep="\t")

parotid = xlrd.open_workbook(
    file_contents=download("https://ndownloader.figshare.com/files/4571341")
)
sheet = parotid.sheet_by_name("Paratid Exosomes")
for i in range(sheet.nrows):
    fields = sheet.row_values(i)
    if "PEBP1" in fields:
        print(
            "PMID:19199708",
            sheet.name,
            i + 1,
            fields[0],
            fields[1].strip(),
            "PEBP1",
            sep="\t",
        )

urine = BeautifulSoup(
    download("https://esbl.nhlbi.nih.gov/UrinaryExosomes/"), "html.parser"
)
for tr in urine.find_all("tr"):
    cells = [td.get_text(" ", strip=True) for td in tr.find_all("td", recursive=False)]
    if "PEBP1" in cells:
        print("NHLBI urinary exosomes", *cells[:4], "references", cells[-1], sep="\t")
