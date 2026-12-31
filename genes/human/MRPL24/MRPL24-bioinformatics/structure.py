"""Measure model 1 heavy-atom contacts using author chain and residue identifiers."""

import argparse
import csv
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
        "V " + atom(protein[i][0]),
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
    with Path(__file__).with_name("chains.tsv").open() as handle:
        ligands = {
            row[1]: (row[2], row[3])
            for row in csv.reader(handle, delimiter="\t")
            if row[0] == "PDBe RNA"
        }
    for pdb in ("3J7Y", "7QI4", "6ZM5"):
        chains = coordinates(pdb, args.coordinate_dir)
        protein = chains["V"]
        rna_name, rna_chain = ligands[pdb]
        rna = chains[rna_chain]
        contact(pdb, f"uL24m / {rna_name}", protein, rna, rna_chain)
        for pos, name, nt, rna_atom in (
            (94, "NE2", 1805, "OP2"),
            (111, "OG", 1805, "OP2"),
        ):
            donor = [v for v in protein if v[0][0] == pos and v[0][2] == name]
            acceptor = [v for v in rna if v[0][0] == nt and v[0][2] == rna_atom]
            contact(pdb, f"uL24m {pos} / {rna_name} {nt}", donor, acceptor, rna_chain)
        leucine = [v for v in protein if v[0][0] == 91]
        contact(pdb, f"Leu91 / {rna_name}", leucine, rna, rna_chain)
        if pdb == "6ZM5":
            contact(pdb, "Leu91 / OXA1L", leucine, chains["u"], "u")
            donor = [v for v in protein if v[0] == (137, "PHE", "O")]
            acceptor = [v for v in chains["u"] if v[0] == (401, "PHE", "N")]
            contact(pdb, "Phe137 / OXA1L Phe401", donor, acceptor, "u")
            contact(pdb, "uL24m / OXA1L", protein, chains["u"], "u")


if __name__ == "__main__":
    main()
