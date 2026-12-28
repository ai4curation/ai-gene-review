"""Extract the six representative accessions from the PANTHER 19.0 species files."""
import csv
import sys

import requests

SPECIES = {"human": "Q9Y399", "budding_yeast": "P32902", "e_coli": "P0A7V0",
           "spinach": "P08242", "arabidopsis": "Q9GCB9", "maize": "Q6R996"}
base = "https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/"
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(("species_file", "sequence_identifier", "PANTHER_subfamily"))
for organism, accession in SPECIES.items():
    filename = "PTHR19.0_" + organism
    response = requests.get(base + filename, timeout=90)
    response.raise_for_status()
    rows = [line.split("\t") for line in response.text.splitlines()
            if line.partition("\t")[0].endswith("UniProtKB=" + accession)]
    if len(rows) != 1:
        raise ValueError(f"Expected one row for {accession} in {filename}, found {len(rows)}")
    out.writerow((filename, rows[0][0], rows[0][3]))
