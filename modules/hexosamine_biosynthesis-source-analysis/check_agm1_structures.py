"""Compare the deposited Agm1 protein entities with the Af293 reference protein.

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


def compare(pdb_id, reference):
    url = f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pdb_id}/1"
    entity = fetch(url)
    identifiers = entity["rcsb_polymer_entity_container_identifiers"]
    mapping, = (
        ref for ref in identifiers["reference_sequence_identifiers"]
        if ref["database_name"] == "UniProt" and ref["provenance_source"] == "SIFTS"
    )
    polymer = entity["entity_poly"]["pdbx_seq_one_letter_code_can"].replace("\n", "")
    reference_sequence = reference["sequence"]["value"]
    blocks = SequenceMatcher(None, reference_sequence, polymer, autojunk=False).get_matching_blocks()
    return {
        "pdb": pdb_id,
        "entity": identifiers["entity_id"],
        "chains": ",".join(sorted(identifiers["auth_asym_ids"])),
        "rcsb_source_species": entity["rcsb_entity_source_organism"][0]["ncbi_scientific_name"],
        "sifts_uniprot": mapping["database_accession"],
        "entity_length": len(polymer),
        "reference": reference["primaryAccession"],
        "reference_length": len(reference_sequence),
        "matching_residues": sum(block.size for block in blocks),
        "identical_blocks_reference_entity": ",".join(
            f"{block.a + 1}-{block.a + block.size}={block.b + 1}-{block.b + block.size}"
            for block in blocks if block.size
        ),
        "source_url": url,
    }


if __name__ == "__main__":
    reference = fetch("https://rest.uniprot.org/uniprotkb/Q4WJF0.json")
    rows = [compare(pdb_id, reference) for pdb_id in ("4BJU", "5OAW")]
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
