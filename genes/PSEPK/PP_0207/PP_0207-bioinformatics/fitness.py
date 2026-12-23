"""Read nitrate nitrogen-source fitness scores from the Borchert KT2440 dataset."""

import argparse
import csv
from pathlib import Path


def nitrate_scores(directory, locus):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        samples = [
            row["expName"]
            for row in csv.DictReader(stream)
            if row["expDesc"].strip().casefold() == "nitrate (n)"
        ]
    if not samples:
        raise ValueError("No nitrate (N) samples in updated_sample_table.csv")

    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        matrix = csv.DictReader(stream)
        missing = sorted(set(["locusId", *samples]) - set(matrix.fieldnames or ()))
        if missing:
            raise ValueError("Missing fitness matrix columns: " + ", ".join(missing))
        scores = next((row for row in matrix if row["locusId"] == locus), None)
    if scores is None:
        raise ValueError(f"No fitness row for {locus}")
    return [(sample, scores[sample]) for sample in samples]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_directory", type=Path, help="Published putida-code/data/raw_data directory")
    parser.add_argument("--locus", default=Path(__file__).resolve().parents[1].name,
                        help="KT2440 locus tag (defaults to the parent gene folder name)")
    args = parser.parse_args()
    try:
        for sample, score in nitrate_scores(args.data_directory, args.locus):
            print(args.locus, sample, score, sep="\t")
    except (OSError, KeyError, ValueError) as error:
        parser.exit(1, f"{error}\n")
