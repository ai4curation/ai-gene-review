"""Print the RCSB entry, SIFTS chain mapping and ligand records for fungal Uap1 structures."""

import csv
import json
import sys
from urllib.request import urlopen

BASE = "https://data.rcsb.org/rest/v1/core"


def fetch(url):
    with urlopen(url, timeout=30) as response:
        return json.load(response)


def structure_record(pdb_id, ligand_entity):
    entry_url = f"{BASE}/entry/{pdb_id}"
    polymer_url = f"{BASE}/polymer_entity/{pdb_id}/1"
    ligand_url = f"{BASE}/nonpolymer_entity/{pdb_id}/{ligand_entity}"
    entry = fetch(entry_url)
    polymer = fetch(polymer_url)["rcsb_polymer_entity_container_identifiers"]
    ligand = fetch(ligand_url)["pdbx_entity_nonpoly"]
    mapping, = (
        ref for ref in polymer["reference_sequence_identifiers"]
        if ref["database_name"] == "UniProt" and ref["provenance_source"] == "SIFTS"
    )
    return {
        "pdb_id": entry["rcsb_id"],
        "polymer_entity": polymer["entity_id"],
        "author_chains": ",".join(sorted(polymer["auth_asym_ids"])),
        "mapping_source": mapping["provenance_source"],
        "uniprot": mapping["database_accession"],
        "ligand_id": ligand["comp_id"],
        "ligand_name": ligand["name"],
        "primary_pmid": entry["rcsb_primary_citation"]["pdbx_database_id_PubMed"],
        "deposition_title": entry["struct"]["title"],
        "entry_url": entry_url,
        "polymer_url": polymer_url,
        "ligand_url": ligand_url,
    }


if __name__ == "__main__":
    records = [
        structure_record("2YQH", "2"),
        structure_record("2YQJ", "4"),
        structure_record("6TN3", "3"),
    ]
    writer = csv.DictWriter(sys.stdout, fieldnames=records[0], delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(records)
