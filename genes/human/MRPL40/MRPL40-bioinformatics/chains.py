"""Identify the modeled partners of human mL40 from PDBe and the original PDB citations."""

import requests


def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.json()


partners = {
    "3j9m": ["8"],
    "5ool": ["8"],
    "6xyw": ["AF", "3", "2"],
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
        if pdb == "6xyw" and chain == "AF":
            assert "Q9M0V5" in ids
        if pdb == "3j7y" and chain == "8":
            listing = get(f"{api}pdb/entry/residue_listing/{pdb}/chain/8")[pdb]
            (segment,) = [
                m for m in uniprot["Q9NQ50"]["mappings"] if m["chain_id"] == "8"
            ]
            for molecule in listing["molecules"]:
                for target in molecule["chains"]:
                    for residue in target["residues"]:
                        if (
                            target["chain_id"] == "8"
                            and residue["author_residue_number"] == 78
                        ):
                            position = (
                                segment["unp_start"]
                                + residue["residue_number"]
                                - segment["start"]["residue_number"]
                            )
                            assert residue["residue_name"] == "SER" and position == 122
                            print(
                                "PDBe SIFTS",
                                "3J7Y",
                                "chain 8",
                                "author Ser78",
                                "Q9NQ50 Ser122",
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
