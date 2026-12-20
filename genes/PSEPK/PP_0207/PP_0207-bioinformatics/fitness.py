"""Report nitrate-nitrogen fitness for this locus from the Borchert et al. data."""
import argparse
import csv
from pathlib import Path


def nitrate_scores(directory, locus):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        samples = [r["expName"] for r in csv.DictReader(stream)
                   if r["expDesc"].casefold() == "nitrate (n)"]
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = next(r for r in csv.DictReader(stream) if r["locusId"] == locus)
    for sample in samples:
        print(locus, sample, scores[sample], sep="\t")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_directory", type=Path, help="Published putida-code/data/raw_data directory")
    args = parser.parse_args()
    nitrate_scores(args.data_directory, Path(__file__).resolve().parents[1].name)
