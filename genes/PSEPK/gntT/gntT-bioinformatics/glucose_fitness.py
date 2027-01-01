"""Print the matched KT2440 glucose fitness table from the Borchert data release."""

import csv
from io import TextIOWrapper
from urllib.request import urlopen

REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
DATA = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"


def rows(filename):
    with urlopen(f"{DATA}/{filename}", timeout=60) as response:
        yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def main():
    samples = {
        row["expName"]: row["concentration_1"]
        for row in rows("updated_sample_table.csv")
        if row["setName"] == "Putida_ML5_set1"
        and row["condition_1"] == "D-Glucose"
        and row["units_1"] == "mM"
        and row["aerobic"] == "Aerobic"
        and not row["condition_2"]
    }
    if not samples:
        raise ValueError("No matching glucose samples in the set 1 metadata")
    fitness = {
        row["locusId"]: row
        for row in rows("rb_tn_Seq_332.csv")
        if row["locusId"] in {"PP_3417", "PP_0652"}
    }
    print("| Experiment | D-glucose (mM) | PP_3417 | PP_0652 |")
    print("| --- | ---: | ---: | ---: |")
    for experiment, concentration in sorted(samples.items()):
        gntt = float(fitness["PP_3417"][experiment])
        pp0652 = float(fitness["PP_0652"][experiment])
        print(f"| {experiment} | {concentration} | {gntt:.3f} | {pp0652:.3f} |")


if __name__ == "__main__":
    main()
