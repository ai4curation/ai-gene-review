"""Extract the OpuA locus from the published KT2440 nitrogen-source fitness matrix."""

import argparse
import csv
from pathlib import Path


GENES = ("PP_2774", "PP_2775")
SUBSTRATES = {"Betaine", "Choline chloride", "Carnitine Hydrochloride", "L-Proline"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path, help="Borchert et al. data/raw_data directory")
    data = parser.parse_args().data
    with (data / "rb_tn_Seq_332.csv").open(newline="") as stream:
        scores = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in GENES}
    with (data / "updated_sample_table.csv").open(newline="") as stream:
        samples = [r for r in csv.DictReader(stream) if r["expGroup"] == "nitrogen source"
                   and r["condition_1"] in SUBSTRATES and not r["condition_2"]]
    if {r["condition_1"] for r in samples} != SUBSTRATES:
        raise ValueError("Missing nitrogen-source conditions")
    print("| Experiment | Nitrogen source | PP_2774 | PP_2775 |")
    print("| --- | --- | ---: | ---: |")
    for r in sorted(samples, key=lambda row: row["expName"]):
        exp = r["expName"]
        values = [f"{float(scores[gene][exp]):.3f}" for gene in GENES]
        print("|", " | ".join([exp, r["condition_1"], *values]), "|")


if __name__ == "__main__":
    main()
