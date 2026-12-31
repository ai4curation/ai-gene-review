"""Compare PANTHER species files and UniProt cross-references for selected bL17 leaves."""

from collections import defaultdict
from pathlib import Path

import requests

family = Path(__file__).parent
targets = {"Q9NRX2", "P0AG44", "P22353", "Q9M385", "Q8LD39", "G7L907", "M1CNA2", "A0A3Q7H4H7"}
by_species = defaultdict(set)
for line in (family / "family.tsv").read_text().splitlines():
    fields = line.split("\t")
    if fields[0] == "leaf" and fields[1] in targets:
        by_species[fields[2].lower()].add(fields[1])
assert set.union(*by_species.values()) == targets

species_names = {
    "arath": "arabidopsis",
    "ecoli": "e_coli",
    "medtr": "barrel_medic",
    "sollc": "tomato",
    "soltu": "potato",
    "yeast": "budding_yeast",
}
base = "https://data.pantherdb.org/ftp/sequence_classifications"


def print_species_rows(release, species, accessions):
    name = f"PTHR{release}_{species_names.get(species, species)}"
    url = f"{base}/{release}/PANTHER_Sequence_Classification_files/{name}"
    response = requests.get(url, timeout=90)
    if response.status_code == 404:
        for acc in sorted(accessions):
            print(name, acc, "species file unavailable (HTTP 404)", sep="\t")
        return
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


for species, accessions in sorted(by_species.items()):
    print_species_rows("19.0", species, accessions)

for species in ("sollc", "soltu"):
    print_species_rows("20.0", species, by_species[species])

response = requests.get(
    "https://rest.uniprot.org/uniprotkb/search",
    params={
        "query": " OR ".join(f"accession:{acc}" for acc in sorted(targets)),
        "fields": "accession,xref_panther",
        "format": "tsv",
        "size": len(targets),
    },
    timeout=60,
)
response.raise_for_status()
lines = response.text.splitlines()
assert lines[0].split("\t") == ["Entry", "PANTHER"]
rows = [line.split("\t") for line in lines[1:]]
assert {accession for accession, _ in rows} == targets
for accession, crossrefs in sorted(rows):
    for subfamily in sorted(ref for ref in crossrefs.split(";") if ":SF" in ref):
        print("UniProtKB PANTHER cross-reference", accession, subfamily, sep="\t")
