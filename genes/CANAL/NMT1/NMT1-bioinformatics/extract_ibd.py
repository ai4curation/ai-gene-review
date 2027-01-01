"""Print the Nmt1 ancestor records from a GO PAINT release IBD.gaf."""
import argparse
import csv
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("gaf", type=Path)
    args = parser.parse_args()
    with args.gaf.open() as handle:
        for row in csv.reader(handle, delimiter="\t"):
            if len(row) >= 9 and row[1] == "PTN000146956" and row[6] == "IBD":
                print("\t".join(row[:9]))

if __name__ == "__main__":
    main()
