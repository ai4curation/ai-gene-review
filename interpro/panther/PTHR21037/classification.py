"""Print release-19 sequence classifications for the uL14m and DUF5522 representatives."""

from collections import defaultdict
from pathlib import Path

import requests

family = Path(__file__).parent
by_species = defaultdict(set)
targets = {"Q6P1L8", "Q5VUE5", "Q1JQ99", "Q7M0E7", "A7RPT1", "A7RYP4"}
for line in (family / "family.tsv").read_text().splitlines():
    fields = line.split("\t")
    if fields[0] == "leaf" and fields[1] in targets:
        by_species[fields[2].lower()].add(fields[1])
assert set.union(*by_species.values()) == targets
base = "https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/"
for species, accessions in sorted(by_species.items()):
    name = "PTHR19.0_" + {
        "bovin": "cow",
        "nemve": "nematostella",
    }.get(species, species)
    response = requests.get(base + name, timeout=90)
    response.raise_for_status()
    found = set()
    for line in response.text.splitlines():
        fields = line.split("\t")
        acc = fields[0].split("UniProtKB=")[-1]
        if acc in accessions:
            print(name, fields[0], fields[2], fields[3], sep="\t")
            found.add(acc)
    for acc in sorted(accessions - found):
        print(name, acc, "no classification in species file", sep="\t")
