"""Check the deposited CpPGM construct against the archived Iowa II protein."""
from pathlib import Path
from urllib.request import urlopen
import json
from io import StringIO

from Bio import SwissProt

folder = Path(__file__).resolve().parent
with (folder.parent / "cgd7_4270-uniprot.txt").open() as handle:
    protein = SwissProt.read(handle)

with urlopen("https://data.rcsb.org/rest/v1/core/polymer_entity/3D8H/1", timeout=30) as response:
    entity = json.load(response)
sequence = entity["entity_poly"]["pdbx_seq_one_letter_code_can"].replace("\n", "")
source, = entity["rcsb_entity_source_organism"]
host, = entity["rcsb_entity_host_organism"]
chains = entity["rcsb_polymer_entity_container_identifiers"]["auth_asym_ids"]
assert str(source["ncbi_taxonomy_id"]) == protein.taxonomy_id[0]
assert entity["rcsb_polymer_entity_container_identifiers"]["uniprot_ids"] == protein.accessions[:1]
assert sequence.endswith(protein.sequence[1:])
tag_length = len(sequence) - len(protein.sequence[1:])
print(f"3D8H entity 1 (chains {', '.join(chains)}) comes from {source['ncbi_scientific_name']} "
      f"and was expressed in {host['ncbi_scientific_name']}.")
print(f"After its {tag_length}-residue N-terminal expression tag, the deposited polymer "
      f"matches residues 2–{len(protein.sequence)} of Q5CXZ9 exactly ({len(protein.sequence)-1} residues).")

url = "https://rest.uniprot.org/unisave/Q5CXZ9?format=txt&versions=103"
with urlopen(url, timeout=30) as response:
    earlier = SwissProt.read(StringIO(response.read().decode()))
assert earlier.sequence == protein.sequence and earlier.annotation_update[1] == 103
subfamily, = [entry[1] for entry in earlier.cross_references
              if entry[0] == "PANTHER" and ":SF" in entry[1]]
print(f"UniSave version 103 assigns Q5CXZ9 to {subfamily}. Its amino acid sequence "
      f"is identical to version {protein.annotation_update[1]}.")
