"""Identify the modeled partners of human mL46 from PDBe and the original PDB citations."""

import requests


def get(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.json()


partners = {
    "3j9m": ["e"],
    "5ool": ["e"],
    "3j6b": ["6", "A"],
    "3j7y": ["e", "B"],
    "6xyw": ["AI", "3"],
    "6zm5": ["e", "B", "u"],
    "7qi4": ["e", "B", "AX", "8"],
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
        if chain == "e":
            assert "Q9H2W6" in ids, (pdb, ids)
        print(
            "PDBe",
            pdb.upper(),
            f"chain {chain}",
            item["molecule_type"],
            "|".join(item["molecule_name"]),
            "|".join(ids) or "no UniProt accession",
            sep="\t",
        )
        if pdb == "6xyw" and chain == "AI":
            assert "Q8L7U3" in ids
        if pdb == "3j7y" and chain == "e":
            listing = get(f"{api}pdb/entry/residue_listing/{pdb}/chain/e")[pdb]
            (segment,) = [
                m for m in uniprot["Q9H2W6"]["mappings"] if m["chain_id"] == "e"
            ]
            for molecule in listing["molecules"]:
                for target in molecule["chains"]:
                    for residue in target["residues"]:
                        if (
                            target["chain_id"] == "e"
                            and residue["author_residue_number"] == 171
                        ):
                            position = (
                                segment["unp_start"]
                                + residue["residue_number"]
                                - segment["start"]["residue_number"]
                            )
                            assert residue["residue_name"] == "PHE" and position == 215
                            print(
                                "PDBe SIFTS",
                                "3J7Y",
                                "chain e",
                                "author Phe171",
                                "Q9H2W6 Phe215",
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
