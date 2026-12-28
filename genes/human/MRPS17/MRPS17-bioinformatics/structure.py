"""Measure uS17m contacts with 12S rRNA and mS26 in two human mitoribosomes."""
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


def inspect(pdb, directory):
    cif = coordinates(pdb, directory)
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    fields = ("pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
              "auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z").split()
    groups = {"uS17m": [], "12S rRNA": [], "mS26": []}
    for model, alt, entity, chain, residue, number, atom, element, x, y, z in zip(
            *(cif["_atom_site." + field] for field in fields)):
        if model != "1" or alt not in {".", "A"} or element in {"H", "D"}:
            continue
        name = names[entity].lower()
        if "us17m" in name or "ribosomal protein s17, mitochondrial" in name:
            group = "uS17m"
        elif "ms26" in name or "ribosomal protein s26, mitochondrial" in name:
            group = "mS26"
        elif "12s" in name and "rrna" in name:
            group = "12S rRNA"
        else:
            continue
        groups[group].append(((chain, residue, int(number), atom), (float(x), float(y), float(z))))
    protein, rna = groups["uS17m"], groups["12S rRNA"]
    if not protein or not rna:
        raise ValueError(f"Missing uS17m or 12S rRNA in {pdb}")
    tree = cKDTree([xyz for _, xyz in rna])
    pairs = {(atom[:3], rna[i][0][:3]) for atom, xyz in protein for i in tree.query_ball_point(xyz, 4.0)}
    print(f"{pdb} uS17m and 12S rRNA have {len(pairs)} distinct residue–nucleotide pairs within 4 Å.")
    partner = groups["mS26"]
    partner_tree = cKDTree([xyz for _, xyz in partner])
    distances, indices = partner_tree.query([xyz for _, xyz in protein])
    nearest = distances.argmin()
    atom = protein[nearest][0]
    neighbor = partner[indices[nearest]][0]
    protein_pairs = {(atom[:3], partner[i][0][:3]) for atom, xyz in protein
                     for i in partner_tree.query_ball_point(xyz, 4.0)}
    print(f"{pdb} uS17m {' '.join(map(str, atom))} to mS26 {' '.join(map(str, neighbor))}: "
          f"{distances[nearest]:.2f} Å; {len(protein_pairs)} distinct uS17m–mS26 residue pairs within 4 Å.")
    for residue, number, atom_name in [("ARG", 5, "NH1"), ("ARG", 73, "NH2"), ("LYS", 78, "NZ")]:
        matches = [(atom, xyz) for atom, xyz in protein if atom[1:] == (residue, number, atom_name)]
        for atom, xyz in matches:
            distance, i = tree.query(xyz)
            print(f"{pdb} uS17m {' '.join(map(str, atom))} to 12S {' '.join(map(str, rna[i][0]))}: {distance:.2f} Å.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path, help="Directory containing 3J9M.cif.gz and 7QI4.cif.gz")
    args = parser.parse_args()
    for entry in ("3J9M", "7QI4"):
        inspect(entry, args.cif_dir)
