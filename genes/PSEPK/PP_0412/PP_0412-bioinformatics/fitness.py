"""Print KT2440 PP_0411–PP_0414 fitness scores in the published substrate panels."""

import csv
from io import TextIOWrapper
from urllib.request import urlopen

REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
DATA = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"
LOCI = ("PP_0411", "PP_0412", "PP_0413", "PP_0414")
SUBSTRATES = {"4-Aminobutyric acid", "Beta-alanine", "spermidine", "Putrescine Dihydrochloride"}


def read_table(filename):
    with urlopen(f"{DATA}/{filename}", timeout=60) as response:
        yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def main():
    samples = [
        row for row in read_table("updated_sample_table.csv")
        if row["condition_1"] in SUBSTRATES
        and row["expGroup"] in {"carbon source", "nitrogen source"}
        and not row["condition_2"]
    ]
    fitness = {
        row["locusId"]: row for row in read_table("rb_tn_Seq_332.csv")
        if row["locusId"] in LOCI
    }
    print("| Experiment | Condition | " + " | ".join(LOCI) + " |")
    print("| --- | --- | ---: | ---: | ---: | ---: |")
    for row in samples:
        experiment = row["expName"]
        values = [f"{float(fitness[locus][experiment]):.3f}" for locus in LOCI]
        print(f"| {experiment} | {row['expDesc']} | " + " | ".join(values) + " |")


if __name__ == "__main__":
    main()
