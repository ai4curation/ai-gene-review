"""Report the matched amino acid nitrogen-source screen in Borchert et al., set 27."""
import argparse
import csv
from pathlib import Path

GENES = ("PP_0656", "PP_0657", "PP_1071")


def main(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        samples = [
            (row["expDesc"], row["expName"]) for row in csv.DictReader(stream)
            if row["setName"] == "Putida_ML5_set27"
            and (row["expDesc"].startswith("L-") or row["expDesc"] == "Glycine (N)")
        ]
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = {row["locusId"]: row for row in csv.DictReader(stream) if row["locusId"] in GENES}
    for condition in sorted({name for name, _ in samples}):
        experiments = sorted(experiment for name, experiment in samples if name == condition)
        if len(experiments) != 2:
            raise ValueError(f"Expected two experiments for {condition}: {experiments}")
        columns = [condition, ", ".join(experiments)]
        for gene in GENES:
            columns.append(", ".join(f"{float(scores[gene][e]):.3f}" for e in experiments))
        print("| " + " | ".join(columns) + " |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    main(parser.parse_args().directory)
