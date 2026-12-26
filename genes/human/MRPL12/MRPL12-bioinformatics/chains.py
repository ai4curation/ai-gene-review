"""Resolve bL12 chain identities, observed residues, model species and primary citations."""

import requests


def get(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r.json()


for pdb, acc in (
    ("7qi4", "P52815"),
    ("7qi4", "Q7Z7H8"),
    ("6zm5", "P52815"),
    ("7o9k", "P52815"),
    ("7o9k", "P49411"),
):
    code = pdb.upper()
    api = "https://www.ebi.ac.uk/pdbe/api/"
    mapping = get(f"{api}mappings/uniprot/{pdb}")[pdb]["UniProt"]
    cover = get(f"{api}pdb/entry/polymer_coverage/{pdb}")[pdb]["molecules"]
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
    if pdb == "7o9k":
        target = "t" if acc == "P49411" else "FF"
        position = 157
        residues = get(f"{api}pdb/entry/residue_listing/{pdb}")[pdb]["molecules"]
        residue = next(
            r
            for m in residues
            for c in m["chains"]
            if c["chain_id"] == target
            for r in c["residues"]
            if r["author_residue_number"] == position
        )
        label = residue["residue_number"]
        segment = next(
            v
            for v in mapping[acc]["mappings"]
            if v["chain_id"] == target
            and v["start"]["residue_number"] <= label <= v["end"]["residue_number"]
        )
        assert (
            segment["unp_end"] - segment["unp_start"]
            == segment["end"]["residue_number"] - segment["start"]["residue_number"]
        )
        mapped = segment["unp_start"] + label - segment["start"]["residue_number"]
        print(
            "PDBe residue",
            code,
            acc,
            target,
            residue["residue_name"],
            f"author {position}",
            f"label {label}",
            f"UniProt {mapped}",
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
