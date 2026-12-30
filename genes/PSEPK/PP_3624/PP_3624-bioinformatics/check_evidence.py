"""Reproduce the PP_3624 rule, ontology and fitness checks with the standard library."""

import argparse
import csv
import json
from pathlib import Path
from urllib.request import Request, urlopen


def get_json(url):
    request = Request(url, headers={"Accept": "application/json"})
    with urlopen(request, timeout=60) as response:
        return json.load(response)


def check_annotation():
    rule = get_json("https://rest.uniprot.org/arba/ARBA00027128?format=json")
    expected = {"IPR001638", "PTHR35936", "Pseudomonadati"}
    for group in rule["mainRule"]["conditionSets"]:
        values = {
            value["value"]
            for condition in group["conditions"]
            if not condition["isNegative"]
            for value in condition["conditionValues"]
        }
        if values == expected:
            print("Matching rule conditions:", ", ".join(sorted(values)))
            break
    else:
        raise ValueError("The matching ARBA condition set has changed")
    print("Rule conclusion:", rule["mainRule"]["annotations"][0]["dbReference"]["id"])
    terms = "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms"
    result = get_json(f"{terms}/GO:0030288/ancestors?relations=is_a,part_of")
    print("GO:0005576 in GO:0030288 ancestors:", "GO:0005576" in result["results"][0]["ancestors"])


def summarize_fitness(directory):
    with (directory / "updated_sample_table.csv").open(newline="") as stream:
        descriptions = {row["expName"]: row["expDesc"] for row in csv.DictReader(stream)}
    with (directory / "rb_tn_Seq_332.csv").open(newline="") as stream:
        row = next(row for row in csv.DictReader(stream) if row["locusId"] == "PP_3624")
    scores = sorted(
        (float(value), name, descriptions[name])
        for name, value in row.items()
        if name != "locusId" and value not in {"", "NA"}
    )
    print(f"{len(scores)} samples with a reported fitness score.")
    for label, (score, experiment, description) in [("Minimum", scores[0]), ("Maximum", scores[-1])]:
        print(f"{label}: {score:.3f} in {experiment} ({description}).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_directory", type=Path, help="raw_data directory from fModules/putida-code")
    args = parser.parse_args()
    check_annotation()
    summarize_fitness(args.data_directory)
