"""Summarize the two KT2440 genes in the published Borchert fitness matrix."""
import argparse
import csv
from pathlib import Path

GENES = ("PP_4955", "PP_4979")


def summarize(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        conditions = {r["expName"]: r["expDesc"] for r in csv.DictReader(stream)}
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        genes = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in GENES}

    for gene in GENES:
        scores = {name: float(v) for name, v in genes[gene].items()
                  if name != "locusId" and v not in ("", "NA")}
        low = min(scores, key=scores.get)
        high = max(scores, key=scores.get)
        print(f"{gene}: {len(scores)} samples")
        for name in (low, high):
            print(f"  {name}: {scores[name]:+.3f} ({conditions[name]})")
        print("  Samples with the same description as the minimum:")
        for name in sorted(scores):
            if conditions[name] == conditions[low]:
                print(f"    {name}: {scores[name]:+.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_data", type=Path, help="putida-code/data/raw_data directory")
    summarize(parser.parse_args().raw_data)
