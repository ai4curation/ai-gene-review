"""Verify the protein on mitochondrial ribosome chains using PDBe SIFTS."""

import requests

for pdb, chain, protein in [
    ("3j7y", "Y", "Q9HD33"),
    ("5ool", "Y", "Q9HD33"),
    ("6nu2", "Y", "Q9HD33"),
    ("6zm5", "Y", "Q9HD33"),
    ("3j9m", "Y", "Q9HD33"),
    ("7qi4", "Y", "Q9HD33"),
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
        print(
            "PDBe SIFTS",
            pdb.upper(),
            f"author chain {chain}",
            accession,
            name,
            sep="\t",
        )
