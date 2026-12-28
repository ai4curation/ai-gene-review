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
    cols = "pdbx_PDB_model_num label_alt_id auth_asym_id auth_seq_id label_comp_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    chains = defaultdict(list)
    for model, alt, chain, pos, res, atom, element, x, y, z in zip(
        *(cif["_atom_site." + col] for col in cols)
    ):
        if (
            model == "1"
            and alt in (".", "A")
            and element not in ("H", "D")
            and res != "HOH"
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
        "5 " + atom(protein[i][0]),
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
        protein = chains["5"]
        if pdb == "6ZM5":
            contact(pdb, "mL37 / OXA1L", protein, chains["u"], "u")
            continue
        for chain, label in (
            ("A", "16S rRNA"),
            ("s", "mL65"),
            ("X", "bL28m"),
            ("D", "uL2m"),
            ("Y", "uL29m"),
            ("U", "uL23m"),
            ("V", "uL24m"),
            ("9", "mL41"),
        ):
            contact(pdb, "mL37 / " + label, protein, chains[chain], chain)
        for pos, prot_atom, nt, rna_atom in (
            (112, "NH2", 2406, "N1"),
            (173, "NH2", 2395, "OP1"),
            (384, "NE2", 2395, "O2'"),
        ):
            a = [v for v in protein if v[0][0] == pos and v[0][2] == prot_atom]
            b = [v for v in chains["A"] if v[0][0] == nt and v[0][2] == rna_atom]
            contact(pdb, f"mL37 {pos} / A{nt}", a, b, "A")
        if pdb == "7QI4":
            contact(pdb, "mL37 / mRNA", protein, chains["Az"], "Az")
            fragment = [entry for entry in protein if 234 <= entry[0][0] <= 249]
            for chain, label in (("Az", "mRNA"), ("A", "16S rRNA")):
                contact(pdb, "mL37 234-249 / " + label, fragment, chains[chain], chain)


if __name__ == "__main__":
    main()
