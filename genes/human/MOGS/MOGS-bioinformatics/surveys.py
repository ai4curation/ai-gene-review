"""Extract the MOGS records from the two human exosome proteomics data sets."""
import csv
from pathlib import Path

from bs4 import BeautifulSoup
import requests
import xlrd

PAROTID = "https://ndownloader.figshare.com/files/4571341"
URINE = "https://esbl.nhlbi.nih.gov/UrinaryExosomes/"


def download(url):
    result = requests.get(url, timeout=45)
    result.raise_for_status()
    return result.content


def parotid_record():
    sheet = xlrd.open_workbook(file_contents=download(PAROTID)).sheet_by_name("Paratid Exosomes")
    columns = sheet.row_values(0)
    rows = [sheet.row_values(i) for i in range(1, sheet.nrows)]
    record, = [dict(zip(columns, row)) for row in rows if row[0] == "IPI00328170.9"]
    values = [record["LocusID"], record["Description"].strip(), record["Gene"],
              f'{int(record["Sequence Count"])} sequences', f'{int(record["SpectrumCount"])} spectra']
    return "PMID:19199708", " | ".join(values), PAROTID


def urinary_record():
    page = BeautifulSoup(download(URINE), "html.parser")
    cells = [[td.get_text(" ", strip=True) for td in tr.find_all("td", recursive=False)]
             for tr in page.find_all("tr")]
    row, = [r for r in cells if len(r) == 8 and r[3] == "NP_006293"]
    if row[7] != "2" or "Large-scale proteomics and phosphoproteomics of urinary exosomes" not in page.get_text():
        raise ValueError("Check the cited study against the database bibliography.")
    return "PMID:19056867", " | ".join((row[0], row[1], row[3], f"{row[2]} peptide", f"reference {row[7]}")), URINE


if __name__ == "__main__":
    with Path(__file__).with_name("surveys.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("study", "data", "source"))
        writer.writerows((parotid_record(), urinary_record()))
