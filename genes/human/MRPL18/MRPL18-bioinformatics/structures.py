"""Report deposited human uL18m and RNA chain identities and distances in native mitochondrial particles."""

import argparse
import gzip
from collections import defaultdict
from hashlib import sha256
from io import StringIO
from pathlib import Path

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def get(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response


def coordinates(pdb, directory):
    filename = pdb.lower() + ".cif.gz"
    local = directory / filename if directory else None
    url = f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{filename[1:3]}/{filename}"
    raw = local.read_bytes() if local and local.is_file() else get(url).content
    print("mmCIF.gz", pdb, sha256(raw).hexdigest(), sep="\t", flush=True)
    cif = MMCIF2Dict(StringIO(gzip.decompress(raw).decode()))
    fields = (
        "pdbx_PDB_model_num",
        "label_alt_id",
        "type_symbol",
        "label_seq_id",
        "auth_asym_id",
        "auth_seq_id",
        "label_comp_id",
        "label_atom_id",
        "Cartn_x",
        "Cartn_y",
        "Cartn_z",
    )
    chains = defaultdict(list)
    for model, alt, element, poly, chain, number, residue, atom, x, y, z in zip(
        *(cif["_atom_site." + k] for k in fields)
    ):
        if (
            model == "1"
            and alt in (".", "A")
            and element not in ("H", "D")
            and poly not in (".", "?")
        ):
            chains[chain].append(
                (
                    (int(number), residue, atom, int(poly)),
                    (float(x), float(y), float(z)),
                )
            )
    return chains


def measure(pdb, label, pchain, protein, rchain, partner):
    p, r = [cKDTree([coords for spec, coords in group]) for group in (protein, partner)]
    dist, near = r.query(p.data)
    i = int(np.argmin(dist))
    pairs = {
        (protein[k][0][0], partner[j][0][0])
        for k, hits in enumerate(p.query_ball_tree(r, 4.0))
        for j in hits
    }

    def label_atom(entry):
        n, res, atom, poly = entry[0]
        return f"{res}{n} {atom} (polymer {poly})"

    print(
        "contact",
        pdb,
        label,
        pchain,
        label_atom(protein[i]),
        rchain,
        label_atom(partner[near[i]]),
        f"{dist[i]:.2f} Å",
        len(pairs),
        "residue pairs within 4 Å",
        sep="\t",
        flush=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coordinate-dir", type=Path)
    args = parser.parse_args()
    api = "https://www.ebi.ac.uk/pdbe/api/"
    for pdb in ("3J7Y", "6ZM5", "7QI4"):
        code = pdb.lower()
        mols = get(f"{api}pdb/entry/molecules/{code}").json()[code]
        mappings = get(f"{api}mappings/uniprot/{code}").json()[code]["UniProt"]
        chains = coordinates(pdb, args.coordinate_dir)
        (pchain,) = {s["chain_id"] for s in mappings["Q9H0U6"]["mappings"]}
        entities = {str(m["entity_id"]): m for m in mols}
        (protein,) = {str(s["entity_id"]) for s in mappings["Q9H0U6"]["mappings"]}
        print(
            "protein",
            pdb,
            pchain,
            "Q9H0U6",
            entities[protein]["molecule_name"][0],
            sep="\t",
        )
        ligands = []
        for mol in mols:
            name = " | ".join(mol["molecule_name"])
            entry_chains = mol["in_chains"]
            # The structural tRNA is distinct from the A, P and E site tRNAs.
            if mol["molecule_type"] == "polyribonucleotide" and (
                "16S" in name or "B" in entry_chains
            ):
                for c in entry_chains:
                    print("RNA", pdb, c, name, "entity", mol["entity_id"], sep="\t")
                    if "16S" in name or c == "B":
                        ligands.append((c, name))
            if any(
                str(s["entity_id"]) == str(mol["entity_id"])
                for s in mappings.get("Q15070", {}).get("mappings", [])
            ):
                for c in entry_chains:
                    print("protein", pdb, c, "Q15070", name, sep="\t")
                    ligands.append((c, name))
        for c, name in ligands:
            measure(pdb, name, pchain, chains[pchain], c, chains[c])
            if "16S" in name:
                sites = [(173, "NH2", 2882), (180, "OE2", 2875)]
            elif c == "B":
                sites = [(86, "OG1", 24)]
            else:
                sites = []
            for pos, atom, nuc in sites:
                site = [v for v in chains[pchain] if v[0][0] == pos and v[0][2] == atom]
                ligand = [v for v in chains[c] if v[0][0] == nuc]
                if site and ligand:
                    measure(pdb, f"{name}, site {pos}", pchain, site, c, ligand)


if __name__ == "__main__":
    main()
