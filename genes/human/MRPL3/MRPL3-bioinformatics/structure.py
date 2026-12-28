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


def contact(pdb, label, protein, target, chain):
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
        "E " + atom(protein[i][0]),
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
    for pdb in ("3J7Y", "7QI4", "6ZM5"):
        chains = coordinates(pdb, args.coordinate_dir)
        protein = chains["E"]
        rna = chains["A"]
        contact(pdb, "uL3m / 16S rRNA", protein, rna, "A")
        for pos, name, nt, rna_atom in (
            (215, "O", 2458, "O2'"),
            (234, "OG1", 3067, "OP1"),
        ):
            residue = [v for v in protein if v[0][0] == pos and v[0][2] == name]
            base = [v for v in rna if v[0][0] == nt and v[0][2] == rna_atom]
            if residue and base:
                contact(pdb, f"uL3m {pos} / 16S {nt}", residue, base, "A")
        proline = [v for v in protein if v[0][0] == 317]
        contact(pdb, "Pro317 / 16S rRNA", proline, rna, "A")
        if pdb in ("7QI4", "6ZM5"):
            chain = "Az" if pdb == "7QI4" else "y"
            contact(pdb, "uL3m / modeled mRNA", protein, chains[chain], chain)
        if pdb == "6ZM5":
            contact(pdb, "uL3m / OXA1L", protein, chains["u"], "u")


if __name__ == "__main__":
    main()
