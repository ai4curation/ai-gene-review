"""Report paired alcohol-growth phenotypes from the Borchert KT2440 fitness compendium."""
import argparse
import csv
from pathlib import Path

GENES = ("PP_2676", "PP_2675")
CONDITIONS = {
    ("Putida_ML5_set16", "Ethanol (C)"),
    ("Putida_ML5_set16", "Butanol (C)"),
    ("Putida_ML5_set16", "1-Pentanol (C)"),
    ("Putida_ML5_set12", "2-methyl-1-butanol (C)"),
}


def main(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        samples = sorted(
            (row["setName"], row["expDesc"], row["expName"])
            for row in csv.DictReader(stream)
            if (row["setName"], row["expDesc"]) in CONDITIONS
        )
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in GENES}
    for group, condition in sorted(CONDITIONS):
        if sum(1 for g, c, _ in samples if (g, c) == (group, condition)) != 2:
            raise ValueError(f"Expected two replicates for {group}, {condition}")
    print("| Alcohol as carbon source | Experiment | PP_2676 (PedG) | PP_2675 (PedF) |")
    print("| --- | --- | ---: | ---: |")
    for _, condition, experiment in samples:
        receptor, cytochrome = (float(scores[g][experiment]) for g in GENES)
        print(f"| {condition} | {experiment} | {receptor:.3f} | {cytochrome:.3f} |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="putida-code/data/raw_data directory")
    main(parser.parse_args().directory)
