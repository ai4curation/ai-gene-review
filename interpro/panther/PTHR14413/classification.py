"""Print release-19 sequence classifications for the bL17 representatives."""

from collections import defaultdict
from pathlib import Path

import requests

family = Path(__file__).parent
by_species = defaultdict(set)
targets = {"Q9NRX2", "P0AG44", "P22353", "Q9M385", "Q8LD39", "G7L907", "M1CNA2"}
for line in (family / "family.tsv").read_text().splitlines():
    fields = line.split("\t")
    if fields[0] == "leaf" and fields[1] in targets:
        by_species[fields[2].lower()].add(fields[1])
assert set.union(*by_species.values()) == targets
base = "https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/"
for species, accessions in sorted(by_species.items()):
    name = "PTHR19.0_" + {
        "ecoli": "e_coli",
        "yeast": "budding_yeast",
        "arath": "arabidopsis",
        "soltu": "potato",
        "medtr": "barrel_medic",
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
