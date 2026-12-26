"""Resolve uL24m chain identities, observed residues, model species and primary citations."""

import requests


def get(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r.json()


def print_rna_record(api, pdb):
    molecules = get(f"{api}pdb/entry/molecules/{pdb}")[pdb]
    (entry,) = [
        molecule for molecule in molecules
        if molecule["molecule_type"] == "polyribonucleotide"
        and any("16S" in name for name in molecule["molecule_name"])
    ]
    (chain,) = entry["in_chains"]
    listing = get(f"{api}pdb/entry/residue_listing/{pdb}/chain/{chain}")[pdb]
    (entity,) = [m for m in listing["molecules"] if str(m["entity_id"]) == str(entry["entity_id"])]
    (polymer,) = [c for c in entity["chains"] if c["chain_id"] == chain]
    observed = [r for r in polymer["residues"] if r["observed_ratio"] > 0]
    (site,) = [r for r in observed if r["author_residue_number"] == 1805 and not r["author_insertion_code"]]
    print(
        "PDBe RNA", pdb.upper(), entry["molecule_name"][0], chain,
        f"entity {entry['entity_id']}", f"polymer length {entry['length']}",
        f"observed author endpoints {observed[0]['author_residue_number']}-{observed[-1]['author_residue_number']}",
        f"author {site['residue_name']}{site['author_residue_number']} = polymer {site['residue_name']}{site['residue_number']}",
        sep="\t",
    )


for pdb, acc in (
    ("3j7y", "Q96A35"),
    ("7qi4", "Q96A35"),
    ("5ool", "Q96A35"),
    ("3j9m", "Q96A35"),
    ("6zm5", "Q96A35"),
    ("6zm5", "Q15070"),
    ("6xyw", "Q9LT09"),
    ("3j6b", "P36534"),
    ("6yws", "Q7RXU7"),
    ("9tvu", "A8J9D9"),
    ("7pkt", "A0A2K3DJU3"),
    ("5mlc", "P27683"),
    ("4ybb", "P60624"),
):
    code = pdb.upper()
    api = "https://www.ebi.ac.uk/pdbe/api/"
    mapping = get(f"{api}mappings/uniprot/{pdb}")[pdb]["UniProt"]
    cover = get(f"{api}pdb/entry/polymer_coverage/{pdb}")[pdb]["molecules"]
    if acc == "Q96A35" and pdb in ("3j7y", "7qi4", "6zm5"):
        print_rna_record(api, pdb)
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
