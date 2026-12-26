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
        if model != "1" or alt not in (".", "A") or element in ("H", "D"):
            continue
        if polymer_position in (".", "?"):
            if pdb != "7QI4" or (chain, res, pos) not in {
                ("AX", "GDP", "503"),
                ("B", "VAL", "101"),
            }:
                continue
            chain = f"{chain}:{res}{pos}"
        chains[chain].append(((int(pos), res, atom), (float(x), float(y), float(z))))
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

    partners = {
        "3J6B": ("6", {"A": "yeast large-subunit rRNA"}),
        "3J7Y": ("e", {"B": "structural mt-tRNA(Val)"}),
        "6XYW": ("AI", {"3": "plant 5S rRNA"}),
        "6ZM5": ("e", {"B": "structural mt-tRNA(Val)", "u": "OXA1L"}),
        "7QI4": ("e", {"B": "structural mt-tRNA(Val)", "AX": "mS29", "8": "mL40"}),
    }
    for pdb, (anchor, ligands) in partners.items():
        chains = coordinates(pdb, args.coordinate_dir)
        if pdb == "7QI4":
            for protein in (anchor, "AX"):
                contact(
                    pdb,
                    f"{protein} / GDP",
                    protein,
                    chains[protein],
                    chains["AX:GDP503"],
                    "AX",
                )
            contact(
                pdb,
                "mL46 / terminal valine",
                anchor,
                chains[anchor],
                chains["B:VAL101"],
                "B",
            )
            o3 = [atom for atom in chains["B"] if atom[0] == (76, "A", "O3'")]
            carbon = [atom for atom in chains["B:VAL101"] if atom[0][2] == "C"]
            assert len(o3) == len(carbon) == 1
            length = np.linalg.norm(np.array(o3[0][1]) - np.array(carbon[0][1]))
            print(
                pdb,
                "tRNA to valine",
                "B A76 O3'",
                "B VAL101 C",
                f"{length:.3f} Å",
                sep="\t",
            )
        if pdb in {"6ZM5", "7QI4"}:
            for pos in (165, 175, 215, 219):
                site = [atom for atom in chains[anchor] if atom[0][0] == pos]
                contact(
                    pdb,
                    f"position {pos} / structural mt-tRNA(Val)",
                    anchor,
                    site,
                    chains["B"],
                    "B",
                )
        for chain_id, name in ligands.items():
            contact(
                pdb,
                "mL46 / " + name,
                anchor,
                chains[anchor],
                chains[chain_id],
                chain_id,
            )


if __name__ == "__main__":
    main()
