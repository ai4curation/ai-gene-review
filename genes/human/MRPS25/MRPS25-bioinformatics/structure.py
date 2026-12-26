"""Measure mS25 contacts in the two independently deposited human mitoribosome models."""
import gzip
import hashlib
import io

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def distances(pdb):
    response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    model = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(model["_entity.id"], model["_entity.pdbx_description"]))
    rna_entities = [(entity, strands) for entity, kind, strands in zip(
        model["_entity_poly.entity_id"], model["_entity_poly.type"], model["_entity_poly.pdbx_strand_id"]
    ) if kind == "polyribonucleotide" and names[entity].lower() in {"12s rrna", "12s mitochondrial rrna"}]
    if len(rna_entities) != 1:
        raise ValueError(f"{pdb}: expected one 12S rRNA entity, found {rna_entities}")
    rna_entity, rna_chain = rna_entities[0]
    if "," in rna_chain:
        raise ValueError(f"{pdb}: expected a single 12S author chain, found {rna_chain}")
    print(f"{pdb} entity {rna_entity} is {names[rna_entity]} (polyribonucleotide), author chain {rna_chain}.")
    fields = "pdbx_PDB_model_num label_alt_id type_symbol auth_asym_id auth_comp_id auth_seq_id auth_atom_id group_PDB Cartn_x Cartn_y Cartn_z".split()
    atoms = []
    for num, alt, element, chain, residue, number, atom, group, x, y, z in zip(*(model["_atom_site." + f] for f in fields)):
        if num == "1" and alt in (".", "A") and element not in ("H", "D"):
            atoms.append(((chain, residue, number, atom), group, (float(x), float(y), float(z))))
    print(f"{pdb} mmCIF sha256 {hashlib.sha256(raw).hexdigest()}")
    protein = [a for a in atoms if a[0][0] == "AT" and a[1] == "ATOM"]
    rna = [a for a in atoms if a[0][0] == rna_chain and a[0][1] in ("A", "C", "G", "U")]
    us17 = [a for a in atoms if a[0][0] == "AN" and a[1] == "ATOM"]

    def nearest(label, left, right):
        tree = cKDTree([a[2] for a in right])
        distances, indices = tree.query([a[2] for a in left])
        i = int(np.argmin(distances))
        print(f"{pdb} {label}: {' '.join(left[i][0])} to {' '.join(right[indices[i]][0])}, {distances[i]:.2f} angstrom.")

    rna_tree = cKDTree([a[2] for a in rna])
    hits = rna_tree.query_ball_point([a[2] for a in protein], 4.0)
    pairs = {(p[0][2], rna[j][0][2]) for p, indices in zip(protein, hits) for j in indices}
    print(f"{pdb} mS25 chain AT and 12S rRNA chain {rna_chain}: {len(pairs)} residue pairs within 4.0 angstrom.")
    nearest("mS25 to 12S", protein, rna)
    nearest("Lys162 side chain to 12S", [a for a in protein if a[0][1:] == ("LYS", "162", "NZ")], rna)
    nearest("Pro72 to uS17m", [a for a in protein if a[0][1:3] == ("PRO", "72")], us17)
    sulfurs = [a for a in atoms if a[0][1] == "CYS" and a[0][3] == "SG"]
    for iron, _, xyz in atoms:
        if iron[:3] != ("AT", "FES", "201") or not iron[3].startswith("FE"):
            continue
        for sulfur, _, position in sulfurs:
            distance = np.linalg.norm(np.subtract(position, xyz))
            if distance <= 3.0:
                print(f"{pdb} cluster ligand: {' '.join(sulfur)} to {' '.join(iron)}, {distance:.2f} angstrom.")


if __name__ == "__main__":
    for entry in ("3J9M", "7QI4"):
        distances(entry)
