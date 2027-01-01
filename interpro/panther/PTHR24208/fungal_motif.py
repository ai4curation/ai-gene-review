"""Retrieve the direct Neurospora motif record from the CIS-BP species archive."""
import csv
import io
import zipfile
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

ARCHIVE_FORM = "https://cisbp.ccbr.utoronto.ca/bulk_archive.php"
OUTPUT = Path(__file__).with_name("fungal-motif.tsv")
FIELDS = ("TF_ID", "TF_Name", "TF_Species", "TF_Status", "Motif_ID", "Motif_Type", "DBID", "PMID")


def main():
    page = requests.post(ARCHIVE_FORM, data={
        "selSpec": "Neurospora_crassa", "Spec[]": "TF_Information", "submit": "Download Species Archive!",
    }, timeout=45)
    page.raise_for_status()
    link = BeautifulSoup(page.content, "html.parser").find("a", string="Download")
    archive = requests.get(urljoin(ARCHIVE_FORM, link["href"]), timeout=60)
    archive.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(archive.content)) as bundle:
        reader = csv.DictReader(io.StringIO(bundle.read("TF_Information.txt").decode()), delimiter="\t")
        rows = [r for r in reader if r["TF_Name"] == "NCU09556" and r["TF_Status"] == "D"]
    if not rows:
        raise ValueError("No direct motif measurement for NCU09556 in this release")
    with OUTPUT.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, FIELDS, delimiter="\t", extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
