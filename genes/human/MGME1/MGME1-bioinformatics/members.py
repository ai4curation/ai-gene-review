"""Look up accession, organism and PANTHER assignment for each named representative."""

import sys
import requests
import xlrd


def fetch(url):
    response = requests.get(url, timeout=45)
    response.raise_for_status()
    return response


for accession in ["Q9BQP7", "Q9CXC3", "A9A291", "A9V0I0", "A7RZT1", "F7BPA9", "Q7Q8T1"]:
    rec = fetch(f"https://rest.uniprot.org/uniprotkb/{accession}.json").json()
    name = rec["proteinDescription"]
    title = (name.get("recommendedName") or name["submissionNames"][0])["fullName"][
        "value"
    ]
    panther = [
        x["id"] for x in rec["uniProtKBCrossReferences"] if x["database"] == "PANTHER"
    ]
    print(
        "UniProt",
        accession,
        rec["organism"]["scientificName"],
        rec["entryType"],
        title,
        ",".join(panther),
        sep="\t",
    )

sheet = xlrd.open_workbook(sys.argv[1], on_demand=True).sheet_by_name(
    "A Mouse MitoCarta3.0"
)
header = sheet.row_values(0)
for i in range(1, sheet.nrows):
    row = sheet.row_values(i)
    if row[header.index("UniProt")] == "Q9CXC3":
        fields = [
            "Symbol",
            "UniProt",
            "MitoCarta3.0_Evidence",
            "MitoCarta3.0_SubMitoLocalization",
        ]
        print(
            "MitoCarta3.0 mouse",
            sheet.name,
            i + 1,
            *[row[header.index(k)] for k in fields],
            sep="\t",
        )
