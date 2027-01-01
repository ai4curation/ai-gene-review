"""Check the PRR27 peptides in Gonzalez-Begne et al. supplementary data (requires xlrd)."""
import argparse
import csv
import hashlib
from pathlib import Path
import xlrd

TABLES = {
    "pr800658c_si_001.xls": "cdc0cc9c8b8c454a5c66891d5f005011",
    "pr800658c_si_002.xls": "60a610b48bafcffd94e7ce4ad7bef358",
}


def compare_peptides(peptides, panel):
    expected = {"OPRPN": "Q99935", "SMR3A": "Q99954", "SMR3B": "P02814", "MUC7": "Q8TAX7"}
    with panel.open() as stream:
        rows = {row["Gene Names (primary)"]: row for row in csv.DictReader(stream, delimiter="\t")}
    for gene, accession in expected.items():
        row = rows[gene]
        if row["Entry"] != accession or not row["Sequence"]:
            raise ValueError(f"Expected a canonical {accession} sequence for {gene}")
        sequence = row["Sequence"].replace("I", "L")
        matches = [peptide for peptide in peptides if peptide.replace("I", "L") in sequence]
        print(f"{gene} {accession} (sequence v{row['Sequence version']}): {len(matches)}/{len(peptides)} peptide matches")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tables", type=Path, help="Directory containing the two published XLS files.")
    parser.add_argument("--comparators", type=Path, help="UniProt canonical sequence TSV for the four salivary comparators.")
    args = parser.parse_args()
    peptides = []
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
                peptides.append(peptide)
                start = sequence.index(peptide) + 1
                print(f"Table S1, row {index+1}: {row[0]} | {row[1]} | {int(row[9])} spectra | Q6MZM9 {start}–{start+len(peptide)-1}")
            else:
                print(f"Table S2, row {index+1}: {row[0]} | {row[1].strip()} | {int(row[2])} peptides | {int(row[3])} spectra | {int(row[4]*100)}% coverage | {int(row[5])} residues")

    if args.comparators:
        if len(set(peptides)) != 2:
            raise ValueError("Expected two distinct PRR27 peptides in Table S1")
        compare_peptides(peptides, args.comparators)


if __name__ == "__main__":
    main()
