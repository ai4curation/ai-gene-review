"""Identify human MiD49 by accession in MitoCoP Table S1."""

import sys
from hashlib import sha256
from pathlib import Path

import openpyxl
from openpyxl.utils import column_index_from_string

ACCESSION = "Q96C03"
mitocop = Path(sys.argv[1])
print("SHA-256", "MitoCoP Table S1", sha256(mitocop.read_bytes()).hexdigest(), sep="\t")

book = openpyxl.load_workbook(mitocop, read_only=True, data_only=True)
for sheet, accession_column, selected in [
    (book.worksheets[1], "C", "A B C H Q AA AC AD BX CE CK"),
    (book.worksheets[2], "B", "A B C D AB AC AI"),
]:
    fields = [column_index_from_string(c) - 1 for c in selected.split()]
    accession_index = column_index_from_string(accession_column) - 1
    rows = enumerate(sheet.values, 1)
    next(rows)
    _, headers = next(rows)
    matches = [(i, row) for i, row in rows if ACCESSION in str(row[accession_index]).split(";")]
    if len(matches) != 1:
        raise ValueError(f"Expected one {ACCESSION} record in {sheet.title}, found {len(matches)}")
    i, row = matches[0]
    cells = [f"{headers[j]}={row[j] if row[j] is not None else 'unreported'}" for j in fields]
    print("MitoCoP Table S1", sheet.title, i, *cells, sep="\t")
