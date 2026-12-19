"""Read PP_4735 fitness scores for matching propanediol experiments from the pinned KT2440 data release."""
import argparse
import csv
from pathlib import Path
from statistics import mean

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("data_dir", type=Path, help="Directory containing the two release CSVs")
directory = parser.parse_args().data_dir

with (directory / "updated_sample_table.csv").open(newline="", encoding="utf-8-sig") as stream:
    experiments = [
        row["expName"]
        for row in csv.DictReader(stream)
        if row["orgId"] == "Putida"
        and row["condition_1"] == "1,2-Propanediol"
        and row["expGroup"] == "carbon source"
        and row["concentration_1"] == "10"
        and row["units_1"] == "mM"
    ]

with (directory / "rb_tn_Seq_332.csv").open(newline="", encoding="utf-8-sig") as stream:
    gene = next(row for row in csv.DictReader(stream) if row["locusId"] == "PP_4735")

scores = [float(gene[experiment]) for experiment in experiments]
for experiment, score in zip(experiments, scores, strict=True):
    print(f"{experiment}\t{score:.3f}")
print(f"mean\t{mean(scores):.4f}")
