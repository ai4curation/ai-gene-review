"""Extract CFAP299 and its spanning group header from Walton et al., Tables 1 and 3.

Input: the original Supplementary Information PDF for PMID:37258679.
https://pmc-oa-opendata.s3.amazonaws.com/PMC10266980.1/41586_2023_6140_MOESM1_ESM.pdf
Run: python read_walton_tables.py 41586_2023_6140_MOESM1_ESM.pdf
Tested with PyMuPDF 1.26.4. Page numbers below count the PDF cover as page 1.
"""

import argparse
from hashlib import sha256
from pathlib import Path

import pymupdf


PDF_SHA256 = "edfd8edd69f443548a218a1252f613d2e9b78c334ed497340652d6787ffe4eda"


def extract_row(page, protein):
    table, = page.find_tables().tables
    rows = table.extract()
    row_index, = [i for i, row in enumerate(rows) if row[1] == protein]
    # The first column spans several protein rows. Use its vertical bounds to
    # establish which group actually covers the selected protein.
    protein_cell = table.rows[row_index].cells[1]
    midpoint = (protein_cell[1] + protein_cell[3]) / 2
    group_index, = [
        i for i, row in enumerate(table.rows)
        if (cell := row.cells[0]) and cell[1] <= midpoint < cell[3]
    ]
    headers = rows[0][:3]
    values = [rows[group_index][0], *rows[row_index][1:3]]
    for cells in (headers, values):
        print("\t".join(" ".join(cell.split()) for cell in cells))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf
    if sha256(pdf.read_bytes()).hexdigest() != PDF_SHA256:
        parser.error("The PDF checksum differs from the published supplement.")
    with pymupdf.open(pdf) as doc:
        for table, page, protein in [(1, 3, "FAP299"), (3, 10, "CFAP299")]:
            print(f"PMID:37258679\tSupplementary Table {table}\tPDF page {page}")
            extract_row(doc[page - 1], protein)


if __name__ == "__main__":
    main()
