"""Extract the protein groups containing the Arabidopsis plastid and mitochondrial uL15 homologs from PMID:32344669 Table S1."""

from hashlib import sha256
from io import BytesIO
from zipfile import ZipFile

import openpyxl
import requests

ARCHIVE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC7226388.1/biomolecules-10-00661-s001.zip"
LOCI = {"AT3G25920", "AT5G64670"}


def main():
    response = requests.get(ARCHIVE, timeout=60)
    response.raise_for_status()
    with ZipFile(BytesIO(response.content)) as archive:
        (path,) = [
            name
            for name in archive.namelist()
            if name.endswith("/TableS1_Leaf_RBPome.xlsx")
        ]
        data = archive.read(path)
    print(
        "PMID:32344669 Table S1", "workbook SHA-256", sha256(data).hexdigest(), sep="\t"
    )
    book = openpyxl.load_workbook(BytesIO(data), read_only=True, data_only=True)
    for title in ("Combined_RBPome", "Quantitative_RBPome", "Semiquantitative_RBPome"):
        sheet = book[title]
        for number, row in enumerate(sheet.values, 1):
            if len(row) < 2 or not isinstance(row[1], str):
                continue
            if not LOCI.intersection(row[1].split(";")):
                continue
            print(
                "PMID:32344669 Table S1",
                title,
                f"row {number}",
                row[0],
                row[1],
                sep="\t",
            )


if __name__ == "__main__":
    main()
