"""Measure uS3m interfaces in four deposited human mitoribosomes."""
import gzip
import hashlib
import io

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def measure(protein, neighbor):
    tree = cKDTree([coord for _, coord in neighbor])
    coords = [coord for _, coord in protein]
    distances, indices = tree.query(coords)
    i = int(np.argmin(distances))
    pairs = {(protein[k][0][:3], neighbor[j][0][:3])
             for k, hits in enumerate(tree.query_ball_point(coords, 4.0)) for j in hits}
    return protein[i][0], neighbor[indices[i]][0], distances[i], len(pairs)


def inspect(pdb):
    response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    polymers = dict(zip(cif["_entity_poly.entity_id"], cif["_entity_poly.type"]))
    targets = [i for i, name in names.items() if polymers.get(i) == "polypeptide(L)" and
               ("us3m" in name.lower() or "ribosomal protein s24, mitochondrial" in name.lower())]
    if len(targets) != 1:
        raise ValueError(f"{pdb}: expected one uS3m polymer, found {targets}")
    target = targets[0]
    rnas = {i for i, name in names.items() if polymers.get(i) == "polyribonucleotide" and
            ("12s" in name.lower() or name.lower() == "mrna" or "messenger rna" in name.lower())}
    partners = {i for i, name in names.items() if pdb == "3J9M" and name.lower() in {"us14m", "ms39"}}
    groups = {i: [] for i in {target} | rnas | partners}
    fields = "pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for model, alt, entity, chain, res, num, atom, element, x, y, z in zip(*(cif["_atom_site." + k] for k in fields)):
        if entity not in groups or model != "1" or alt not in (".", "A") or element in ("H", "D"):
            continue
        if entity in rnas and res not in ("A", "C", "U", "G"):
            continue
        groups[entity].append(((chain, res, num, atom), (float(x), float(y), float(z))))
    protein = groups[target]
    print(pdb, "mmCIF sha256", hashlib.sha256(raw).hexdigest())
    for entity in sorted(rnas | partners):
        neighbor = groups[entity]
        if not neighbor:
            continue
        left, right, distance, pairs = measure(protein, neighbor)
        print(f"{pdb} uS3m to {names[entity]}: {' '.join(left)} to {' '.join(right)}, "
              f"{distance:.2f} angstrom, {pairs} residue pairs within 4 angstrom.")
        if pdb == "7QI4" and "12s" in names[entity].lower():
            lys = [item for item in protein if item[0][1:] == ("LYS", "165", "NZ")]
            left, right, distance, _ = measure(lys, neighbor)
            print(f"{pdb} uS3m Lys165 to 12S: {' '.join(left)} to {' '.join(right)}, {distance:.2f} angstrom.")


if __name__ == "__main__":
    for pdb in ("3J9M", "7QI4", "6ZM5", "8ANY"):
        inspect(pdb)
