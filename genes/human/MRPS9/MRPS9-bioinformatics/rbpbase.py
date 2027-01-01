"""Extract the first six native cells of the MRPS9 row of RBPbase's human workbook."""
import argparse
import hashlib
from pathlib import Path
from openpyxl import load_workbook

parser = argparse.ArgumentParser()
parser.add_argument("workbook", type=Path, help="https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx")
args = parser.parse_args()
ws = load_workbook(args.workbook, read_only=True, data_only=True).active
ws.reset_dimensions()
rows = ws.iter_rows(max_col=6, values_only=True)
headers = next(rows)
for row_number, row in enumerate(rows, 2):
    if row[0] == "MRPS9":
        print("# Source https://apps.embl.de/rbpbase/data/RBPbase_Hs_DescriptiveID.xlsx")
        print("# SHA256", hashlib.sha256(args.workbook.read_bytes()).hexdigest())
        print(f"# {ws.title}, row {row_number}, columns A-F. Data cells in source order.")
        for idx, header in enumerate(headers):
            print(f"# {chr(65+idx)}", str(header).replace("\n", " / "))
        print("\t".join(str(v) for v in row))
        break
else:
    raise SystemExit("MRPS9 not found")
