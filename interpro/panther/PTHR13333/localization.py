"""Extract the cell-localization result for the fission-yeast family member."""
import requests
import xlrd

url = ("https://static-content.springer.com/esm/art%3A10.1038%2Fnbt1222/"
       "MediaObjects/41587_2006_BFnbt1222_MOESM9_ESM.xls")
response = requests.get(url, timeout=45)
response.raise_for_status()
book = xlrd.open_workbook(file_contents=response.content)
sheet = book.sheet_by_name("nbt1222-S9")
headers = sheet.row_values(0)
columns = [headers.index(label) for label in ("Gene ID", "Gene Name", "Sequence Results", "Localization")]
row, = [i for i in range(1, sheet.nrows) if sheet.cell_value(i, columns[1]) == "SPAC13G7.11"]
print("PMID:16823372", sheet.name, row + 1, *(sheet.cell_value(row, col) for col in columns), sep="\t")
