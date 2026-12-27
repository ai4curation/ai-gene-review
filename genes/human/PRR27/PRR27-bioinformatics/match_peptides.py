"""Check the PRR27 peptides in Gonzalez-Begne et al. supplementary data (requires xlrd)."""
import argparse
import hashlib
from pathlib import Path
import xlrd

TABLES = {
    "pr800658c_si_001.xls": "cdc0cc9c8b8c454a5c66891d5f005011",
    "pr800658c_si_002.xls": "60a610b48bafcffd94e7ce4ad7bef358",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tables", type=Path, help="Directory containing the two published XLS files.")
    args = parser.parse_args()
    record = Path(__file__).resolve().parents[1] / "PRR27-uniprot.txt"
    sequence = "".join(record.read_text().split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0].split())
    for filename, checksum in TABLES.items():
        data = (args.tables / filename).read_bytes()
        if hashlib.md5(data).hexdigest() != checksum:
            raise ValueError(f"{filename} differs from the publisher's supplement")
        sheet = xlrd.open_workbook(file_contents=data).sheet_by_index(0)
        for index in range(1, sheet.nrows):
            row = sheet.row_values(index)
            if row[0] != "IPI00414884.3":
                continue
            if filename.endswith("001.xls"):
                peptide = row[1].split(".")[1]
                start = sequence.index(peptide) + 1
                print(f"Table S1, row {index+1}: {row[0]} | {row[1]} | {int(row[9])} spectra | Q6MZM9 {start}–{start+len(peptide)-1}")
            else:
                print(f"Table S2, row {index+1}: {row[0]} | {row[1].strip()} | {int(row[2])} peptides | {int(row[3])} spectra | {int(row[4]*100)}% coverage | {int(row[5])} residues")


if __name__ == "__main__":
    main()
