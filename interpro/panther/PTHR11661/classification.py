"""Print release-19 sequence classifications for the uL11 tree representatives."""

from collections import defaultdict
from pathlib import Path

import requests

family = Path(__file__).parent
by_species = defaultdict(set)
targets = {
    "Q9Y3B7",
    "P30050",
    "P35979",
    "P23358",
    "P0CX53",
    "P0CX54",
    "P0A7J7",
    "P53875",
    "Q9MAP3",
    "Q9FF52",
    "P50883",
    "Q9LFH5",
    "Q9SVW7",
}
for line in (family / "family.tsv").read_text().splitlines():
    fields = line.split("\t")
    if fields[0] == "leaf" and fields[1] in targets:
        by_species[fields[2].lower()].add(fields[1])
assert set.union(*by_species.values()) == targets
base = "https://data.pantherdb.org/ftp/sequence_classifications/19.0/PANTHER_Sequence_Classification_files/"
for species, accessions in sorted(by_species.items()):
    name = "PTHR19.0_" + {
        "arath": "arabidopsis",
        "yeast": "budding_yeast",
        "ecoli": "e_coli",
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
