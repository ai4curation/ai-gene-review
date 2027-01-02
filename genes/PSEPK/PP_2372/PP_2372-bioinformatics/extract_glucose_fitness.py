"""Extract the PP_2372 glucose measurements from the published fitness and sample CSVs."""
import argparse
import csv
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path, help="Directory containing both original CSVs")
    args = parser.parse_args()
    with (args.source_dir / "rb_tn_Seq_332.csv").open(newline="") as matrix:
        (fitness,) = (row for row in csv.DictReader(matrix) if row["locusId"] == "PP_2372")
    fields = ["expName", "expGroup", "condition_1", "condition_2"]
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow([*fields, "locusId", "fitness"])
    with (args.source_dir / "updated_sample_table.csv").open(newline="") as samples:
        for sample in csv.DictReader(samples):
            if (sample["expGroup"], sample["condition_1"], sample["condition_2"]) == ("carbon source", "D-Glucose", ""):
                writer.writerow([*(sample[key] for key in fields), fitness["locusId"], fitness[sample["expName"]]])


if __name__ == "__main__":
    main()
