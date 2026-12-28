"""Read the human MRPS30 protein group and summary rows from PMID:34800366 Table S1."""
import argparse
from hashlib import sha256
from pathlib import Path

import openpyxl


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    path = parser.parse_args().workbook
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    print("MitoCoP Table S1 sha256", sha256(path.read_bytes()).hexdigest())
    groups, summary = book.worksheets[1:3]
    [(i, row)] = [(i, row) for i, row in enumerate(groups.values, 1) if row[2] == "Q9NP92"]
    print("MitoCoP", groups.title, f"row {i}", f"group {row[0]}", f"accessions {row[2]}",
          f"majority {row[3]}", f"leading {row[4]}", sep="\t")
    [(i, row)] = [(i, row) for i, row in enumerate(summary.values, 1) if row[1:3] == ("Q9NP92", "MRPS30")]
    print("MitoCoP", summary.title, f"row {i}", f"group {row[0]}", row[1], row[2], sep="\t")


if __name__ == "__main__":
    main()
