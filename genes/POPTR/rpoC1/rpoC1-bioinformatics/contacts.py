"""Report nearest heavy atoms of one modeled protein to DNA, Zn and Mg (model 1)."""
import argparse
import gzip
from pathlib import Path

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def report(path, chain):
    with gzip.open(path, "rt") as handle:
        cif = MMCIF2Dict(handle)
    descriptions = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"], strict=True))
    types = dict(zip(cif["_entity_poly.entity_id"], cif["_entity_poly.type"], strict=True))

    def column(name):
        return np.array(cif["_atom_site." + name])

    entity = column("label_entity_id")
    model = (column("pdbx_PDB_model_num") == "1") & ~np.isin(column("type_symbol"), ["H", "D"])
    chains = column("auth_asym_id")
    residue = column("auth_comp_id")
    number = column("auth_seq_id")
    atom = column("auth_atom_id")
    xyz = np.column_stack([column("Cartn_" + axis) for axis in "xyz"]).astype(float)
    protein_ids = [key for key, value in types.items() if value == "polypeptide(L)"]
    dna_ids = [key for key, value in types.items() if value == "polydeoxyribonucleotide"]
    protein = np.flatnonzero(model & (chains == chain) & np.isin(entity, protein_ids))
    if not len(protein):
        raise ValueError(f"No protein atoms in author chain {chain}")
    tree = cKDTree(xyz[protein])
    print(f"{cif['_entry.id'][0]} model 1, author chain {chain}: {descriptions[entity[protein[0]]]}.")
    for label, mask in [("DNA", np.isin(entity, dna_ids)), ("Zn", residue == "ZN"), ("Mg", residue == "MG")]:
        targets = np.flatnonzero(model & mask)
        if not len(targets):
            print(f"No modeled {label} atoms.")
            continue
        distances, nearest = tree.query(xyz[targets])
        i = int(np.argmin(distances))
        source = protein[nearest[i]]
        target = targets[i]
        def identify(j):
            return f"{chains[j]}:{residue[j]}{number[j]}:{atom[j]}"
        print(f"Nearest {label} heavy-atom pair: {identify(source)} to {identify(target)}, {distances[i]:.2f} Å.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="gzipped PDBx/mmCIF coordinates")
    parser.add_argument("chain", help="author chain ID of the protein")
    args = parser.parse_args()
    report(args.archive, args.chain)
