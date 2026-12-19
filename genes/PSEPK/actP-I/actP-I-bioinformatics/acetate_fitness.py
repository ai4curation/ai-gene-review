"""Summarize KT2440 ActP paralog fitness on acetate from the Borchert et al. release."""
import argparse
import csv
from contextlib import contextmanager
from io import TextIOWrapper
from pathlib import Path
from urllib.request import urlopen

REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
BASE = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"
LOCI = ("PP_1743", "PP_2797", "PP_3272")


@contextmanager
def table(name, directory):
    if directory is None:
        source = urlopen(f"{BASE}/{name}", timeout=60)
    else:
        source = (directory / name).open("rb")
    with TextIOWrapper(source, encoding="utf-8-sig", newline="") as stream:
        yield csv.DictReader(stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, help="Read the two release CSVs locally")
    args = parser.parse_args()
    with table("updated_sample_table.csv", args.data_dir) as rows:
        samples = [
            row for row in rows
            if row["setName"] == "Putida_ML5_set1"
            and row["condition_1"] == "Potassium acetate"
            and row["units_1"] == "mM"
            and row["aerobic"] == "Aerobic"
            and not row["condition_2"]
        ]
    if not samples:
        raise ValueError("No matched aerobic potassium acetate samples in set 1")
    with table("rb_tn_Seq_332.csv", args.data_dir) as rows:
        genes = {row["locusId"]: row for row in rows if row["locusId"] in LOCI}

    print("| Experiment | Acetate (mM) | PP_1743 | PP_2797 | PP_3272 |")
    print("| --- | ---: | ---: | ---: | ---: |")
    for sample in sorted(samples, key=lambda row: row["expName"]):
        experiment = sample["expName"]
        scores = " | ".join(f"{float(genes[locus][experiment]):.3f}" for locus in LOCI)
        print(f"| {experiment} | {sample['concentration_1']} | {scores} |")


if __name__ == "__main__":
    main()
