"""Resolve uL3 chain identities, observed residues, model species and primary citations."""

import requests


def get(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r.json()


for pdb, acc in (
    ("3j7y", "P09001"),
    ("7qi4", "P09001"),
    ("5ool", "P09001"),
    ("3j9m", "P09001"),
    ("6zm5", "P09001"),
    ("6zm5", "Q15070"),
    ("6xyw", "Q9LRN8"),
    ("3j6b", "P31334"),
    ("6hix", "Q580R4"),
    ("9tvu", "A8JE35"),
    ("7pkt", "A0A2K3E681"),
    ("5mlc", "P82191"),
    ("4ybb", "P60438"),
):
    code = pdb.upper()
    api = "https://www.ebi.ac.uk/pdbe/api/"
    mapping = get(f"{api}mappings/uniprot/{pdb}")[pdb]["UniProt"]
    cover = get(f"{api}pdb/entry/polymer_coverage/{pdb}")[pdb]["molecules"]
    if pdb == "6xyw":
        molecules = get(f"{api}pdb/entry/molecules/{pdb}")[pdb]
        entry = next(
            v
            for v in molecules
            if str(v["entity_id"]) == str(mapping[acc]["mappings"][0]["entity_id"])
        )
        for src in entry["source"]:
            print(
                "PDBe",
                code,
                acc,
                entry["molecule_name"][0],
                src.get("organism_scientific_name"),
                "modeled sequence length",
                len(entry["sequence"]),
                sep="\t",
            )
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
            c["observed"] for m in cover for c in m["chains"] if c["chain_id"] == chain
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
