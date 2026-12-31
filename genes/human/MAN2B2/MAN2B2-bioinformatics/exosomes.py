"""Extract the MAN2B2 row from Principe et al., Supplemental Table 2."""
import csv
from io import BytesIO
from pathlib import Path

import requests
from openpyxl import load_workbook

SOURCE = "https://www.ebi.ac.uk/biostudies/files/S-EPMC3773505/NIHMS502285-supplement-Supplemental_Table_2.xlsx"
SAMPLES = ("PCa_1", "PCa_2", "NC_1", "NC_2")


def main():
    response = requests.get(SOURCE, timeout=45)
    response.raise_for_status()
    book = load_workbook(BytesIO(response.content), read_only=True, data_only=True)
    rows = iter(book["SI Table 2"].values)
    header = next(row for row in rows if row[0] == "Protein IDs")
    record, = [dict(zip(header, row)) for row in rows if row[0] == "Q9Y2E5"]
    counts = [f"{sample}={record['Unique peptides EPS Exo_' + sample]}" for sample in SAMPLES]
    record_text = " | ".join((record["Protein IDs"], record["Protein names"], record["Gene names"],
                              "Unique peptides: " + ", ".join(counts)))
    with Path(__file__).with_name("exosomes.tsv").open("w") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("source", "record", "url"))
        writer.writerow(("PMID:23533145 Supplemental Table 2", record_text, SOURCE))


if __name__ == "__main__":
    main()
