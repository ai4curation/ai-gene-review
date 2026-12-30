"""Extract the two human family members from MitoCarta3.0 and MitoCoP Table S1."""

import sys
from hashlib import sha256
from pathlib import Path

import openpyxl
import xlrd
from openpyxl.utils import column_index_from_string

mitocarta, mitocop = map(Path, sys.argv[1:])
for title, path in [("MitoCarta3.0", mitocarta), ("MitoCoP Table S1", mitocop)]:
    print("SHA-256", title, sha256(path.read_bytes()).hexdigest(), sep="\t")
genes = {"MRPL14", "C1orf53"}
sheet = xlrd.open_workbook(mitocarta).sheet_by_index(1)
found = set()
for i in range(sheet.nrows):
    row = sheet.row_values(i)
    if row[2] in genes:
        found.add(row[2])
        print(
            "MitoCarta3.0", sheet.name, i + 1, row[2], row[15], row[7], row[6], sep="\t"
        )
for gene in sorted(genes - found):
    print("MitoCarta3.0", sheet.name, gene, "no row by gene symbol", sep="\t")
book = openpyxl.load_workbook(mitocop, read_only=True, data_only=True)
for sheet, gene_column, selected in [
    (list(book)[1], 7, "A C H Q AC AD BX CE CK"),
    (list(book)[2], 2, "A B C D AB AC AI"),
]:
    columns = [column_index_from_string(c) - 1 for c in selected.split()]
    header = None
    found = set()
    for i, row in enumerate(sheet.values, 1):
        if i == 1:
            group_header = row
            continue
        if i == 2:
            header = row
            if gene_column == 7:
                classifications = []
                for group_name in ("Subtractive proteomics", "Spatial proteomics"):
                    j = group_header.index(group_name)
                    if header[j] != "Classification":
                        raise ValueError(f"Expected a Classification column for {group_name}")
                    classifications.append((group_name.split()[0].lower(), j))
            continue
        symbols = set(str(row[gene_column]).split(";"))
        for gene in sorted(genes & symbols):
            found.add(gene)
            fields = [
                f"{header[j]}={row[j] if row[j] is not None else 'unreported'}"
                for j in columns
            ]
            print("MitoCoP Table S1", sheet.title, i, gene, *fields, sep="\t")
            if gene == "C1orf53" and gene_column == 7:
                print(
                    "MitoCoP classifications",
                    sheet.title,
                    i,
                    gene,
                    *(f"{label}={row[j]}" for label, j in classifications),
                    sep="\t",
                )
    assert found == genes
