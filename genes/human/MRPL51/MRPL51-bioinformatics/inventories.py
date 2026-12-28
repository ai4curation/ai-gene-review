"""Identify human mL51 by accession in MitoCarta 3.0 and MitoCoP Table S1."""

import sys
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd
from openpyxl.utils import column_index_from_string

ACCESSION = "Q4U2R6"
mitocarta, mitocop = map(Path, sys.argv[1:])
for name, path in [("MitoCarta3.0", mitocarta), ("MitoCoP Table S1", mitocop)]:
    print("SHA-256", name, sha256(path.read_bytes()).hexdigest(), sep="\t")

sheet = xlrd.open_workbook(mitocarta).sheet_by_index(1)
matches = [i for i in range(sheet.nrows) if sheet.cell_value(i, 15) == ACCESSION]
if len(matches) != 1:
    raise ValueError(f"Expected one MitoCarta entry for {ACCESSION}, found {matches}")
i = matches[0]
row = sheet.row_values(i)
print("MitoCarta3.0", sheet.name, i + 1, row[2], row[15], row[7], row[6], sep="\t")

book = openpyxl.load_workbook(mitocop, read_only=True, data_only=True)
for sheet, accession_column, selected in [
    (book.worksheets[1], "C", "A C E H Q AF AI AO BX CE CK"),
    (book.worksheets[2], "B", "A B C D AB AC AI"),
]:
    fields = [column_index_from_string(c) - 1 for c in selected.split()]
    accession_index = column_index_from_string(accession_column) - 1
    rows = enumerate(sheet.values, 1)
    next(rows)
    _, headers = next(rows)
    accessions = {ACCESSION, "A0A087WU28", "A0A0B4J2C1"}
    matches = [
        (i, row) for i, row in rows
        if accessions.intersection(str(row[accession_index]).split(";"))
    ]
    expected = 2 if sheet == book.worksheets[1] else 1
    if len(matches) != expected:
        raise ValueError(f"Expected {expected} mL51 records in {sheet.title}, found {len(matches)}")
    for i, row in matches:
        cells = [f"{headers[j]}={row[j] if row[j] is not None else 'unreported'}" for j in fields]
        print("MitoCoP Table S1", sheet.title, i, *cells, sep="\t")
