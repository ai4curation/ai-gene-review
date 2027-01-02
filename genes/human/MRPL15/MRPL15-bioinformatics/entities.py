"""Identify structural molecules from PDBe, including author numbering on human 16S RNA."""

import requests
from Bio.Align import PairwiseAligner

API = "https://www.ebi.ac.uk/pdbe/api/"
# Entries include the yeast, kinetoplastid, plant, bacterial and human structures used in the review.
ENTRIES = (
    "3j7y",
    "6zm5",
    "7qi4",
    "3j6b",
    "6hix",
    "6xyw",
    "5mlc",
    "4ybb",
    "9tvu",
    "7pkt",
)
HUMAN = ENTRIES[:3]


def pdbe(endpoint, pdb):
    response = requests.get(f"{API}{endpoint}/{pdb}", timeout=60)
    response.raise_for_status()
    return response.json()[pdb]


def check_sequence(pdb, name, chain, sequence, accession):
    response = requests.get(
        f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=30
    )
    response.raise_for_status()
    canonical = response.json()["sequence"]["value"]
    aligner = PairwiseAligner(
        mode="global",
        match_score=2,
        mismatch_score=-1,
        open_gap_score=-5,
        extend_gap_score=-1,
    )
    aln = aligner.align(canonical, sequence)[0]
    count = aln.counts()
    print(
        "sequence",
        pdb.upper(),
        name,
        chain,
        len(sequence),
        accession,
        len(canonical),
        "aligned",
        count.identities + count.mismatches,
        "identical",
        count.identities,
        sep="\t",
    )


def main():
    for pdb in ENTRIES:
        molecules = pdbe("pdb/entry/molecules", pdb)
        annotations = pdbe("mappings/uniprot", pdb)["UniProt"]
        for molecule in molecules:
            entity = str(molecule["entity_id"])
            name = " | ".join(molecule["molecule_name"])
            chains = molecule["in_chains"]
            accessions = sorted(
                acc
                for acc, record in annotations.items()
                if any(str(m["entity_id"]) == entity for m in record["mappings"])
            )
            is_uL15 = any(token in name.lower() for token in ("ul15", "l18e/l15"))
            chosen_alga = (pdb, chains[0]) in {("9tvu", "L"), ("7pkt", "k")}
            is_rna = pdb in HUMAN and molecule["molecule_type"] == "polyribonucleotide"
            if not (is_uL15 or chosen_alga or is_rna or "Q15070" in accessions):
                continue
            organism = ", ".join(
                s["organism_scientific_name"]
                for s in molecule.get("source", [])
                if s.get("organism_scientific_name")
            )
            print(
                "molecule",
                pdb.upper(),
                entity,
                molecule["molecule_type"],
                name,
                ",".join(chains),
                ",".join(accessions) or "-",
                organism or "-",
                sep="\t",
            )
            if chosen_alga:
                check_sequence(
                    pdb,
                    name,
                    chains[0],
                    molecule["sequence"],
                    "A0A2K3CXF2" if pdb == "9tvu" else "A0A2K3D8F3",
                )
            if is_rna and "16S" in name:
                listing = pdbe("pdb/entry/residue_listing", pdb)
                for record in listing["molecules"]:
                    if str(record["entity_id"]) != entity:
                        continue
                    for chain in record["chains"]:
                        for residue in chain["residues"]:
                            auth = residue["author_residue_number"]
                            if auth in (1760, 2016, 2034, 2294):
                                print(
                                    "16S numbering",
                                    pdb.upper(),
                                    name,
                                    chain["chain_id"],
                                    residue["residue_name"],
                                    "author",
                                    auth,
                                    "polymer",
                                    residue["residue_number"],
                                    sep="\t",
                                )


if __name__ == "__main__":
    main()
