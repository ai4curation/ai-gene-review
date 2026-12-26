"""Measure human mS26 contacts in model 1 of four deposited mitoribosomes."""
import argparse
import gzip
import hashlib
import io
from pathlib import Path

import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def coordinates(pdb, directory):
    if directory:
        raw = (directory / f"{pdb}.cif.gz").read_bytes()
    else:
        response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=90)
        response.raise_for_status()
        raw = response.content
    data = gzip.decompress(raw)
    print(f"{pdb} mmCIF sha256 {hashlib.sha256(data).hexdigest()}")
    return MMCIF2Dict(io.StringIO(data.decode()))


def atoms(cif):
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    groups = {"mS26": [], "12S rRNA": [], "mRNA": [], "uS17m": []}
    fields = ("pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
              "auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z").split()
    for model, alt, entity, chain, residue, number, atom, element, x, y, z in zip(
            *(cif["_atom_site." + name] for name in fields)):
        if model != "1" or alt not in {".", "A"} or element in {"H", "D"}:
            continue
        name = names[entity].lower()
        if name == "ms26" or "ribosomal protein s26, mitochondrial" in name:
            group = "mS26"
        elif name == "us17m" or "ribosomal protein s17, mitochondrial" in name:
            group = "uS17m"
        elif "12s" in name and "rrna" in name:
            group = "12S rRNA"
        elif name == "mrna":
            group = "mRNA"
        else:
            continue
        groups[group].append(((chain, residue, int(number), atom), (float(x), float(y), float(z))))
    return groups


def contacts(pdb, protein, name, partner):
    tree = cKDTree([xyz for _, xyz in partner])
    distances, neighbors = tree.query([xyz for _, xyz in protein])
    i = distances.argmin()
    def identity(atom):
        return " ".join(map(str, atom))
    print(f"{pdb} mS26 {identity(protein[i][0])} to {name} {identity(partner[neighbors[i]][0])}: "
          f"{distances[i]:.2f} Å.")
    pairs = {(atom[:3], partner[j][0][:3]) for atom, xyz in protein for j in tree.query_ball_point(xyz, 4.0)}
    print(f"{pdb} mS26 and {name} have {len(pairs)} distinct residue pairs within 4 Å.")
    if name == "12S rRNA":
        atom_names = ("NH2", "NE") if pdb == "7QI4" else ("NH2",)
        for atom_name in atom_names:
            [(atom, xyz)] = [(a, x) for a, x in protein if a[1:] == ("ARG", 27, atom_name)]
            distance, j = tree.query(xyz)
            print(f"{pdb} mS26 {identity(atom)} to {name} {identity(partner[j][0])}: {distance:.2f} Å.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path, help="Read the four PDBID.cif.gz files from this directory")
    args = parser.parse_args()
    for pdb in ("3J9M", "7QI4", "8ANY", "6ZM5"):
        groups = atoms(coordinates(pdb, args.cif_dir))
        protein = groups["mS26"]
        if not protein or {a[0] for a, _ in protein} != {"AU"}:
            raise ValueError(f"Unexpected mS26 chain in {pdb}")
        for name in ("12S rRNA", "uS17m", "mRNA"):
            if pdb == "3J9M" and name == "mRNA" and not groups[name]:
                continue
            contacts(pdb, protein, name, groups[name])


if __name__ == "__main__":
    main()
