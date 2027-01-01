"""Summarize Gogl et al., Supplementary Data 1, for the Q9ULH0 GOA partners.

Input: Supplementary Data 1 from PMID:36115835.
https://pmc-oa-opendata.s3.amazonaws.com/PMC9482650.2/41467_2022_33018_MOESM4_ESM.xlsx
SHA-256: ada912921164f0a79630c6a714b9ff264a7217ad3e646153ef498eb456206795
Run with the workbook as the sole argument. Read the locally cached UniProt
cross-references to map partners to the protein symbols used in the supplement.
"""
import re
import sys
from pathlib import Path

import openpyxl

folder = Path(__file__).resolve().parent.parent
record = (folder / "KIDINS220-uniprot.txt").read_text()
partners = dict(re.findall(r"CC +Q9ULH0; (\w+): (\w+); NbExp=", record))
aliases = {"PDZK1": "NHERF3", "PATJ": "Inadl", "WHRN": "DFNB31"}
book = openpyxl.load_workbook(sys.argv[1], read_only=True, data_only=True)
sheet = book["DMI map"]
rows = sheet.iter_rows(max_col=270, values_only=True)
header = next(rows)
for row in rows:
    if "KIDINS220" in row[:8]:
        for accession, partner in sorted(partners.items()):
            symbol = aliases.get(partner, partner).upper()
            scores = [(domain, value) for domain, value in zip(header, row)
                      if isinstance(domain, str) and (domain.upper() == symbol or
                          domain.upper().startswith(symbol + "_")) and isinstance(value, (int, float))]
            assert scores, (partner, row[:8])
            results = ", ".join(f"{domain}={value:.3f}" for domain, value in scores)
            print(f"Q9ULH0 | {accession} | {partner} | {results}")
        break
else:
    raise ValueError("Q9ULH0 peptide absent from DMI map")
