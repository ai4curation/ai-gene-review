"""Verify the protein on mitochondrial ribosome chains using PDBe SIFTS."""

import requests

for pdb, chain, protein in [
    ("3j7y", "P", "Q9H0U6"),
    ("5ool", "P", "Q9H0U6"),
    ("6zm5", "P", "Q9H0U6"),
    ("7qi4", "P", "Q9H0U6"),
]:
    url = f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb}"
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    records = response.json()[pdb]["UniProt"]
    found = [
        (accession, record["name"])
        for accession, record in records.items()
        if any(segment["chain_id"] == chain for segment in record["mappings"])
    ]
    if not any(accession == protein for accession, name in found):
        raise ValueError(f"{pdb} chain {chain}: expected {protein}, found {found}")
    for accession, name in sorted(found):
        print("PDBe SIFTS", pdb.upper(), f"author chain {chain}", accession, name, sep="\t")
