"""Compare the KT2440 UniProt sequence with the observed PAO1 bL34 chain in 7UNR."""
import json
from pathlib import Path
from urllib.request import urlopen


def fetch_json(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


folder = Path(__file__).resolve().parent
record = (folder.parent / "rpmH-uniprot.txt").read_text()
sequence_block = record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//", 1)[0]
target = "".join(sequence_block.split())

entry = "7unr"
root = "https://www.ebi.ac.uk/pdbe/api/pdb/entry"
entities = fetch_json(f"{root}/molecules/{entry}")[entry]
protein, = (entity for entity in entities if "rpmH" in (entity.get("gene_name") or []))
entity_id = protein["entity_id"]
chain, = protein["in_struct_asyms"]
author_chain, = protein["in_chains"]
source, = protein["source"]
sequence = protein["sequence"]
coverage = fetch_json(f"{root}/polymer_coverage/{entry}")[entry]["molecules"]
molecule, = (item for item in coverage if item["entity_id"] == entity_id)
observed_chain, = (item for item in molecule["chains"] if item["struct_asym_id"] == chain)
span, = observed_chain["observed"]
first = span["start"]["residue_number"]
last = span["end"]["residue_number"]
entity = fetch_json(f"https://data.rcsb.org/rest/v1/core/polymer_entity/{entry}/{entity_id}")
accession, = entity["rcsb_polymer_entity_container_identifiers"]["uniprot_ids"]
matches = sum(a == b for a, b in zip(target, sequence, strict=True))
print(f"PDB {entry.upper()} entity {entity_id}, {protein['synonym']}, is {source['organism_scientific_name']} "
      f"{accession} (chain {chain}, author chain {author_chain}). Residues {first}–{last} are observed.")
print(f"KT2440 bL34 (P0A161) and the deposited PAO1 chain are identical at {matches} of "
      f"{len(target)} positions in a full-length ungapped comparison.")
print(f"KT2440  {target}\nPAO1    {sequence}")
