"""Identify the modeled partners of human mL40 from PDBe and the original PDB citations."""

import requests


def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.json()


partners = {
    "3j7y": ["8", "B"],
    "6zsg": ["8", "r2", "r3"],
    "6zm5": ["8", "AA", "y", "u"],
    "7qi4": ["8", "AA", "Az", "B"],
}
for pdb, chains in partners.items():
    api = "https://www.ebi.ac.uk/pdbe/api/"
    entities = get(f"{api}pdb/entry/molecules/{pdb}")[pdb]
    uniprot = get(f"{api}mappings/uniprot/{pdb}")[pdb]["UniProt"]
    for chain in chains:
        (item,) = [
            m
            for m in entities
            if chain in m["in_chains"]
            and m["molecule_type"]
            in (
                "polypeptide(L)",
                "polyribonucleotide",
                "polydeoxyribonucleotide/polyribonucleotide hybrid",
            )
        ]
        ids = sorted(
            key
            for key, entry in uniprot.items()
            if any(
                m["entity_id"] == int(item["entity_id"]) and m["chain_id"] == chain
                for m in entry["mappings"]
            )
        )
        if chain == "8":
            assert "Q9NQ50" in ids, (pdb, ids)
        print(
            "PDBe",
            pdb.upper(),
            f"chain {chain}",
            item["molecule_type"],
            "|".join(item["molecule_name"]),
            "|".join(ids) or "no UniProt accession",
            sep="\t",
        )
    citation = get(f"https://data.rcsb.org/rest/v1/core/entry/{pdb}")[
        "rcsb_primary_citation"
    ]
    print(
        "RCSB",
        pdb.upper(),
        "PMID:" + str(citation["pdbx_database_id_PubMed"]),
        citation["title"],
        sep="\t",
    )
