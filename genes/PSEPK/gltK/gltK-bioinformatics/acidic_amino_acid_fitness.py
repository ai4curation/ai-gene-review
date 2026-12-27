"""Print the KT2440 Aat operon fitness scores in single-substrate Glu/Asp conditions."""

import csv
from io import TextIOWrapper
from urllib.request import urlopen

REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
DATA = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"
SUBSTRATES = {
    "L-Glutamic acid monopotassium salt monohydrate": "L-glutamate",
    "L-Aspartate": "L-aspartate",
}
LOCI = ("PP_1071", "PP_1070", "PP_1069", "PP_1068")


def records(filename):
    with urlopen(f"{DATA}/{filename}", timeout=60) as response:
        yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def main():
    samples = sorted(
        (row["expName"], SUBSTRATES[row["condition_1"]], row["expGroup"])
        for row in records("updated_sample_table.csv")
        if row["orgId"] == "Putida"
        and row["condition_1"] in SUBSTRATES
        and not row["condition_2"]
        and row["aerobic"] == "Aerobic"
        and row["units_1"] == "mM"
        and float(row["concentration_1"]) == 10
        and row["expGroup"] in {"carbon source", "nitrogen source"}
    )
    if not samples:
        raise ValueError("No matching KT2440 samples in the deposited metadata")
    fitness = {row["locusId"]: row for row in records("rb_tn_Seq_332.csv") if row["locusId"] in LOCI}
    print("| Experiment | Substrate | Role in medium | " + " | ".join(LOCI) + " |")
    print("| --- | --- | --- | ---: | ---: | ---: | ---: |")
    for experiment, substrate, role in samples:
        scores = [f"{float(fitness[locus][experiment]):.3f}" for locus in LOCI]
        print("| " + " | ".join([experiment, substrate, role, *scores]) + " |")


if __name__ == "__main__":
    main()
