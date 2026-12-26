"""Extract the MRPS26 result from the RBPbase human capture workbook."""
import argparse
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import openpyxl
import requests

URL = "https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx"
STUDY = "RBPBASE000000007.1"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, help="Read a previously downloaded RBPbase workbook")
    args = parser.parse_args()
    if args.workbook:
        raw = args.workbook.read_bytes()
    else:
        response = requests.get(URL, timeout=60)
        response.raise_for_status()
        raw = response.content
    book = openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True)
    print("RBPbase workbook sha256", sha256(raw).hexdigest())
    for sheet in book:
        # The released workbook declares A1 as its used range. Read the actual rows.
        sheet.reset_dimensions()
        rows = sheet.values
        header = next(rows)
        targets = [i for i, cell in enumerate(header) if STUDY in str(cell)]
        if not targets:
            continue
        [column] = targets
        [(index, row)] = [(index, row) for index, row in enumerate(rows, 2)
                          if row[:2] == ("MRPS26", "ENSG00000125901")]
        print("RBPbase", sheet.title, str(header[column]).replace("\n", " | "),
              f"{openpyxl.utils.get_column_letter(column + 1)}{index}", *row[:2], row[column], sep="\t")
        return
    raise ValueError(f"Study {STUDY} absent from workbook")


if __name__ == "__main__":
    main()
