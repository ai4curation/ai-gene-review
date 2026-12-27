"""Read the Q9CXC3 protein-group result in the mESC worksheet of PXD000143."""

import sys
import xlrd

sheet = xlrd.open_workbook(sys.argv[1], on_demand=True).sheet_by_name("mESC")
fields = [
    "Gene.Names",
    "Uniprot",
    "hmC",
    "Log2_Ratio.H.L.Normalized.hmC_forward",
    "Log2_Ratio.H.L.Normalized.hmC_reverse",
]
header = sheet.row_values(0)
for i in range(1, sheet.nrows):
    row = sheet.row_values(i)
    if "Q9CXC3" in row[header.index("Uniprot")].split(";"):
        print(
            "PXD000143",
            sheet.name,
            i + 1,
            *[f"{k}={row[header.index(k)]}" for k in fields],
            sep="\t",
        )
