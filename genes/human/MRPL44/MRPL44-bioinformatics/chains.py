"""Resolve mL44 chain identity, residue coverage and primary citation in each deposition."""

import requests


def get(route, pdb):
    response = requests.get("https://www.ebi.ac.uk/pdbe/api/" + route + "/" + pdb, timeout=45)
    response.raise_for_status()
    return response.json()[pdb]


for pdb, accession in (("3j7y", "Q9H9J2"), ("3j9m", "Q9H9J2"), ("5ool", "Q9H9J2"), ("5oom", "Q9H9J2"), ("7qi4", "Q9H9J2"), ("6zm5", "Q9H9J2")):
    record = get("mappings/uniprot", pdb)["UniProt"][accession]
    chains = sorted({row["chain_id"] for row in record["mappings"]})
    print("PDBe", pdb.upper(), "UniProt", accession, record["identifier"], ",".join(chains), sep="\t")
    for molecule in get("pdb/entry/polymer_coverage", pdb)["molecules"]:
        for chain in molecule["chains"]:
            if chain["chain_id"] in chains:
                ranges = [
                    f"{seg['start']['author_residue_number']}–{seg['end']['author_residue_number']}"
                    for seg in chain["observed"]
                ]
                print(
                    "PDBe",
                    pdb.upper(),
                    chain["chain_id"],
                    "observed author residues",
                    ", ".join(ranges),
                    sep="\t",
                )
    entry = requests.get(f"https://data.rcsb.org/rest/v1/core/entry/{pdb.upper()}", timeout=45)
    entry.raise_for_status()
    citation = entry.json()["rcsb_primary_citation"]
    print(
        "RCSB",
        pdb.upper(),
        "primary publication",
        f"PMID:{citation['pdbx_database_id_PubMed']}",
        sep="\t",
    )
