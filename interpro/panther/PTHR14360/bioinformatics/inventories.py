"""Read human MCUR1 and CCDC90B from MitoCarta3.0 and MitoCoP Table S1."""
from pathlib import Path
import sys
import openpyxl
from bs4 import BeautifulSoup
import requests
from openpyxl.utils import column_index_from_string

mitocop = Path(sys.argv[1])
accessions = {"Q96AQ8", "Q9GZT6"}
url = "https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html"
response = requests.get(url, timeout=45)
response.raise_for_status()
table = BeautifulSoup(response.content, "html.parser")
for tr in table.select("tr"):
    cells = [td.get_text(" ", strip=True).replace("&nbsp", " ") for td in tr.select("td")]
    if cells and cells[0] in {"MCUR1", "CCDC90B"}:
        print("MitoCarta3.0", cells[0], cells[2], cells[4], cells[5], sep="\t")
book = openpyxl.load_workbook(mitocop, read_only=True, data_only=True)
for sheet, column, selected in [
        (book.worksheets[1], "C", "A C H Q AC AD BX CE CK"),
        (book.worksheets[2], "B", "A B C D AB AC AI")]:
    rows = enumerate(sheet.values, 1)
    next(rows)
    _, headers = next(rows)
    fields = [column_index_from_string(x)-1 for x in selected.split()]
    for i, row in rows:
        matches = accessions.intersection(str(row[column_index_from_string(column)-1]).split(";"))
        for accession in sorted(matches):
            print("MitoCoP Table S1", sheet.title, i, accession,
                  *(f"{headers[j]}={row[j] if row[j] is not None else 'unreported'}" for j in fields), sep="\t")
