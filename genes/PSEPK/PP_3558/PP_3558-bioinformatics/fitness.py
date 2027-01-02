"""Print KT2440 HutX, HutW and HutT fitness for the candidate substrates."""

import csv
from io import TextIOWrapper
from urllib.request import urlopen

REVISION = "f68ee007573255e9ef2fc63385037a79620d983d"
DATA = f"https://raw.githubusercontent.com/fModules/putida-code/{REVISION}/data/raw_data"
LOCI = ("PP_3558", "PP_3559", "PP_5031")
SOLUTES = {"L-Histidine", "L-Proline", "Choline chloride", "Carnitine Hydrochloride", "Betaine"}


def read_table(filename):
    with urlopen(f"{DATA}/{filename}", timeout=60) as response:
        yield from csv.DictReader(TextIOWrapper(response, encoding="utf-8-sig", newline=""))


def main():
    scores = {row["locusId"]: row for row in read_table("rb_tn_Seq_332.csv") if row["locusId"] in LOCI}
    print("| Experiment | Condition | " + " | ".join(LOCI) + " |")
    print("| --- | --- | ---: | ---: | ---: |")
    for sample in read_table("updated_sample_table.csv"):
        if (sample["condition_1"] in SOLUTES and not sample["condition_2"]
                and sample["expGroup"] in {"carbon source", "nitrogen source"}):
            experiment = sample["expName"]
            values = [f"{float(scores[locus][experiment]):.3f}" for locus in LOCI]
            print(f"| {experiment} | {sample['expDesc']} | " + " | ".join(values) + " |")


if __name__ == "__main__":
    main()
