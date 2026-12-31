"""Extract the MTAP detection from the authors' Urinary Exosome Protein Database."""
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup

URL = "https://esbl.nhlbi.nih.gov/UrinaryExosomes/"
COLUMNS = ["Protein Name", "Gene Name", "Peptide #", "RefSeq", "Reference"]


def main():
    response = requests.get(URL, timeout=45)
    response.raise_for_status()
    page = BeautifulSoup(response.content, "html.parser")
    table = next(t for t in page.find_all("table") if t.find("th", string="Peptide #"))
    header = [cell.get_text(strip=True) for cell in table.find_all("th")]
    matches = []
    for row in table.find_all("tr"):
        cells = [cell.get_text(strip=True) for cell in row.find_all("td", recursive=False)]
        if len(cells) != len(header):
            continue
        record = dict(zip(header, cells))
        if record["Gene Name"] == "MTAP":
            matches.append([record[key] for key in COLUMNS])
    if not matches:
        raise ValueError("No MTAP record in the urinary exosome table")
    with Path(__file__).with_name("urinary_exosomes.tsv").open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows(matches)


if __name__ == "__main__":
    main()
