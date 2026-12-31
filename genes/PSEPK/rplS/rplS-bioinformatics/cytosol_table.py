# /// script
# dependencies = ["xlrd==2.0.2"]
# ///
"""Print the reviewed E. coli bL19 hit from Ishihama et al., Table S2."""
import hashlib
from urllib.request import urlopen

import xlrd

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls"
SHA256 = "99661bdd916d25344a85bdd2c15eb459cea9e1511a29c6f1d123517e492137b0"


def main():
    with urlopen(URL, timeout=30) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Supplement differs from the reviewed workbook")
    sheet = xlrd.open_workbook(file_contents=data).sheet_by_name("Sheet1")
    rows = [i for i in range(sheet.nrows) if sheet.cell_value(i, 1) == "P02420"]
    if len(rows) != 1:
        raise ValueError(f"Expected one P02420 row, found {len(rows)}")
    i = rows[0]
    print(f"{sheet.name}, row {i + 1}: " + " | ".join(sheet.row_values(i)[:3]))


if __name__ == "__main__":
    main()
