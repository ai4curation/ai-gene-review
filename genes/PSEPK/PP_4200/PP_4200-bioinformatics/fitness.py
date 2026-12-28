"""Report fitness extremes and the matched samples from the same experiment set."""
import argparse
import csv
from pathlib import Path

LOCI = ("PP_4200", "PP_4270", "PP_0521", "PP_4246")


def report(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        conditions = {r["expName"]: (r["setName"], r["expDesc"]) for r in csv.DictReader(stream)}
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        rows = {r["locusId"]: r for r in csv.DictReader(stream) if r["locusId"] in LOCI}

    for locus in LOCI:
        scores = {k: float(v) for k, v in rows[locus].items() if k != "locusId" and v not in ("", "NA")}
        print(f"{locus}: {len(scores)} samples")
        for label, extreme in [("minimum", min), ("maximum", max)]:
            sample = extreme(scores, key=scores.get)
            group, condition = conditions[sample]
            print(f"  {label}: {sample} {scores[sample]:+.3f}, {condition} ({group})")
            for other in sorted(scores):
                if other != sample and conditions[other] == conditions[sample]:
                    print(f"    {other} {scores[other]:+.3f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_data", type=Path, help="Published putida-code/data/raw_data directory")
    report(parser.parse_args().raw_data)
