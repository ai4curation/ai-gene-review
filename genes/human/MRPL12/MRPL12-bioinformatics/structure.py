"""Measure model 1 heavy-atom contacts using author chain and residue identifiers."""

import argparse
from collections import defaultdict
from gzip import decompress
from hashlib import sha256
from io import StringIO
from pathlib import Path

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def coordinates(pdb, directory):
    name = pdb.lower() + ".cif.gz"
    local = directory / name if directory else None
    if local and local.exists():
        raw = local.read_bytes()
    else:
        response = requests.get(
            f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{name[1:3]}/{name}",
            timeout=90,
        )
        response.raise_for_status()
        raw = response.content
    print(pdb, "mmCIF.gz sha256", sha256(raw).hexdigest(), sep="\t")
    cif = MMCIF2Dict(StringIO(decompress(raw).decode()))
    cols = "pdbx_PDB_model_num label_alt_id label_seq_id auth_asym_id auth_seq_id label_comp_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    chains = defaultdict(list)
    for model, alt, polymer_position, chain, pos, res, atom, element, x, y, z in zip(
        *(cif["_atom_site." + col] for col in cols)
    ):
        if (
            model == "1"
            and alt in (".", "A")
            and element not in ("H", "D")
            and polymer_position not in (".", "?")
        ):
            chains[chain].append(
                ((int(pos), res, atom), (float(x), float(y), float(z)))
            )
    return chains


def contact(pdb, label, protein_chain, protein, target, chain):
    a, b = (cKDTree([xyz for _, xyz in group]) for group in (protein, target))
    distances, indices = b.query(a.data)
    i = int(np.argmin(distances))
    pairs = {
        (protein[k][0][0], target[j][0][0])
        for k, hits in enumerate(a.query_ball_tree(b, 4.0))
        for j in hits
    }

    def atom(spec):
        pos, res, name = spec
        return f"{res}{pos} {name}"

    print(
        pdb,
        label,
        protein_chain + " " + atom(protein[i][0]),
        chain + " " + atom(target[indices[i]][0]),
        f"{distances[i]:.2f} Å",
        f"{len(pairs)} residue pairs within 4 Å",
        sep="\t",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--coordinate-dir", type=Path, help="Optional directory with pdb.cif.gz files"
    )
    args = parser.parse_args()
    for pdb, stalk, mRNA in (
        ("7QI4", ("t", "u", "v", "w", "x", "y"), "Az"),
        ("6ZM5", ("t1", "t2", "t3", "t4", "t5", "t6"), "y"),
        ("7O9K", ("FF",), None),
    ):
        chains = coordinates(pdb, args.coordinate_dir)
        for name in stalk:
            protein = chains[name]
            if pdb == "7O9K":
                contact(pdb, "bL12m CTD / mtEF-Tu", name, protein, chains["t"], "t")
                ala = [v for v in protein if v[0][:2] == (181, "ALA")]
                contact(pdb, "Ala181 / mtEF-Tu", name, ala, chains["t"], "t")
            else:
                contact(pdb, "bL12m NTD / MRPL10", name, protein, chains["I"], "I")
                contact(
                    pdb, "bL12m NTD / modeled mRNA", name, protein, chains[mRNA], mRNA
                )
                contact(pdb, "bL12m NTD / 16S rRNA", name, protein, chains["A"], "A")
                if pdb == "6ZM5":
                    contact(pdb, "bL12m NTD / OXA1L", name, protein, chains["u"], "u")


if __name__ == "__main__":
    main()
