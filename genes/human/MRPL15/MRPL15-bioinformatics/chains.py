"""Verify the protein on mitochondrial ribosome chains using PDBe SIFTS."""

import requests

for pdb, chain, protein in [
    ("3j7y", "M", "Q9P015"),
    ("3j9m", "M", "Q9P015"),
    ("5ool", "M", "Q9P015"),
    ("6zm5", "M", "Q9P015"),
    ("7qi4", "M", "Q9P015"),
    ("3j6b", "J", "P36520"),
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
