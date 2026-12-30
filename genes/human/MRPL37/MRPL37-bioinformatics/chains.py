"""Match mL37 and its paralog mL65 to deposited chains and primary publications."""

import requests


def get(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r.json()


for pdb in ("3j7y", "7qi4", "5ool", "3j9m", "6zm5", "6ydp"):
    code = pdb.upper()
    api = "https://www.ebi.ac.uk/pdbe/api/"
    mapping = get(f"{api}mappings/uniprot/{pdb}")[pdb]["UniProt"]
    cover = get(f"{api}pdb/entry/polymer_coverage/{pdb}")[pdb]["molecules"]
    accessions = ["A0A287BIV6"] if pdb == "6ydp" else ["Q9BZE1"]
    if pdb in ("3j7y", "7qi4"):
        accessions.append("Q9NP92")
    for acc in accessions:
        for chain in sorted({m["chain_id"] for m in mapping[acc]["mappings"]}):
            print(
                "PDBe",
                code,
                acc,
                mapping[acc]["identifier"],
                "chain " + chain,
                sep="\t",
            )
            coverage = next(
                c["observed"]
                for m in cover
                for c in m["chains"]
                if c["chain_id"] == chain
            )
            ranges = [
                f"{v['start']['author_residue_number']}-{v['end']['author_residue_number']}"
                for v in coverage
            ]
            print(
                "PDBe",
                code,
                acc,
                "observed author residues",
                ",".join(ranges),
                sep="\t",
            )
    citation = get(f"https://data.rcsb.org/rest/v1/core/entry/{code}")[
        "rcsb_primary_citation"
    ]
    print(
        "RCSB",
        code,
        "PMID:" + str(citation["pdbx_database_id_PubMed"]),
        citation["title"],
        sep="\t",
    )
