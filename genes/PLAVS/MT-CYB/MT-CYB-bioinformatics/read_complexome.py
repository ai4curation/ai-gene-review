"""Extract identifying fields from Evers et al., deposited study S-EPMC8217502.

Pass Supplementary Data 1 (MOESM4, XLSX) and Supplementary Information
(MOESM1, PDF), available in the Files directory of the BioStudies record.
"""
import argparse
from contextlib import closing

import pymupdf
from openpyxl import load_workbook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook")
    parser.add_argument("supplement")
    args = parser.parse_args()
    print("# Evers et al., Supplementary Data 1 and Supplementary Table 1")
    print("\nStudy S-EPMC8217502, DOI 10.1038/s41467-021-23919-x, PMID 34155201.")
    print("https://www.ebi.ac.uk/biostudies/studies/S-EPMC8217502")
    print("\nProfiles for analyzed Proteins, columns A, E, F, G and I:")
    with closing(load_workbook(args.workbook, read_only=True, data_only=True)) as book:
        rows = book["Profiles for analyzed Proteins"].iter_rows(min_row=5, max_col=9, values_only=True)
        for row in rows:
            if row[4] == "Gene ID" or row[5] in {"Cytb", "Cytc1", "Rieske"}:
                print("\t".join(str(row[i]) for i in (0, 4, 5, 6, 8)))
    print("\nSample Name / Parasite Stage / Parasite strain (Supplementary Table 1, first two samples):")
    with pymupdf.open(args.supplement) as doc:
        text = next(page.get_text() for page in doc if "Supplementary Table 1. Description of all samples" in page.get_text())
    lines = [line.strip() for line in text.splitlines()]
    for label in ("GCT1Da", "GCT1Db"):
        start = lines.index(label)
        print("\t".join(lines[start:start + 3]))


if __name__ == "__main__":
    main()
