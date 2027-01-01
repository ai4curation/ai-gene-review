"""Extract the Iojap locus and compartment from Zybailov et al., Table S1."""
import csv
import sys
import requests
import xlrd

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC2291561.1/pone.0001994.s002.xls"


def main():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    sheet = xlrd.open_workbook(file_contents=response.content).sheet_by_name("suppltable1")
    row, = (i for i in range(sheet.nrows) if sheet.cell_value(i, 1) == "AT3G12930.1")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["PMID", "table", "worksheet", "row", "gene model", "protein", "localization"])
    writer.writerow(["18431481", "S1", sheet.name, row + 1,
                     *(sheet.cell_value(row, i) for i in (1, 3, 8))])


if __name__ == "__main__":
    main()
