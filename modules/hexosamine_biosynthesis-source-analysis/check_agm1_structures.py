"""Compare the Agm1 PDB entities with Af293 and both SIFTS accessions.

From this directory, run `python3 check_agm1_structures.py | diff -u agm1-structures.tsv -`.
Each block gives 1-based inclusive residue ranges as reference=entity.
The count sums the lengths of those identical blocks.
"""

import csv
import json
import sys
from difflib import SequenceMatcher
from urllib.request import urlopen


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def load_entity(pdb_id):
    url = f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb_id}/1"
    entity = fetch(url)
    identifiers = entity["rcsb_polymer_entity_container_identifiers"]
    mapping, = (
        ref for ref in identifiers["reference_sequence_identifiers"]
        if ref["database_name"] == "UniProt" and ref["provenance_source"] == "SIFTS"
    )
    polymer = entity["entity_poly"]["pdbx_seq_one_letter_code_can"].replace("\n", "")
    fields = {
        "pdb": pdb_id,
        "entity": identifiers["entity_id"],
        "chains": ",".join(sorted(identifiers["auth_asym_ids"])),
        "rcsb_source_species": entity["rcsb_entity_source_organism"][0]["ncbi_scientific_name"],
        "sifts_uniprot": mapping["database_accession"],
        "entity_length": len(polymer),
    }
    return fields, polymer, url


def compare(polymer, reference):
    sequence = reference["sequence"]["value"]
    blocks = SequenceMatcher(None, sequence, polymer, autojunk=False).get_matching_blocks()
    return {
        "reference": reference["primaryAccession"],
        "reference_length": len(sequence),
        "matching_residues": sum(block.size for block in blocks),
        "identical_blocks_reference_entity": ",".join(
            f"{block.a + 1}-{block.a + block.size}={block.b + 1}-{block.b + block.size}"
            for block in blocks if block.size
        ),
    }


if __name__ == "__main__":
    entities = [load_entity(pdb) for pdb in ("4BJU", "5OAW")]
    accessions = ("Q4WJF0", "B0XPI4", "A0AAN4PR83")
    references = [fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.json") for acc in accessions]
    identical = entities[0][1] == entities[1][1]
    rows = []
    for fields, polymer, url in entities:
        for reference in references:
            rows.append({
                **fields,
                **compare(polymer, reference),
                "4bju_5oaw_sequences_identical": str(identical).lower(),
                "source_url": url,
            })
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
