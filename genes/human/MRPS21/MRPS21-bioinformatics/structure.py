"""Recalculate bS21 contacts in human mitoribosomes and the spinach plastid ribosome."""
import gzip
import hashlib
import io
from collections import defaultdict

import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def inspect(pdb, target, rrna, mrna=None):
    response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    polymer = set(cif["_entity_poly.entity_id"])
    columns = ("pdbx_PDB_model_num", "label_alt_id", "type_symbol", "label_entity_id",
               "auth_asym_id", "auth_comp_id", "auth_seq_id", "auth_atom_id",
               "Cartn_x", "Cartn_y", "Cartn_z")
    chains = defaultdict(list)
    for model, alt, element, entity, chain, residue, pos, atom, x, y, z in zip(
            *(cif["_atom_site." + field] for field in columns)):
        if model == "1" and alt in (".", "A") and element not in ("H", "D") and entity in polymer:
            chains[(chain, names[entity])].append(((residue, pos, atom), (float(x), float(y), float(z))))
    key, = [k for k in chains if k[0] == target and "S21" in k[1].upper()]
    protein = chains.pop(key)
    tree = cKDTree([xyz for _, xyz in protein])
    print(f"{pdb} model 1, bS21 author chain {target}, mmCIF SHA-256 {hashlib.sha256(raw).hexdigest()}.")
    neighbors = []
    for (chain, name), partner in sorted(chains.items()):
        coords = [xyz for _, xyz in partner]
        distances, indices = tree.query(coords)
        if min(distances) <= 4.0:
            neighbors.append(f"{name} ({chain})")
        if chain == rrna and "RNA" in name.upper():
            partner_tree = cKDTree(coords)
            contacts = {(protein[i][0][1], partner[j][0][1])
                        for i, hits in enumerate(tree.query_ball_tree(partner_tree, 4.0)) for j in hits}
            print(f"{pdb}: {len(contacts)} distinct bS21–{name} residue pairs within 4.0 angstrom.")
            if pdb == "3J9M":
                for pos in ("47", "52"):
                    nearest = min((partner_tree.query(xyz), label) for label, xyz in protein if label[1] == pos)
                    (distance, j), label = nearest
                    print(f"{pdb}: {target} {' '.join(label)} to {chain} {' '.join(partner[j][0])}, {distance:.2f} angstrom.")
        if chain == mrna and "RNA" in name.upper():
            print(f"{pdb}: shortest bS21–{name} heavy-atom distance is {min(distances):.2f} angstrom.")
    print(f"{pdb}: polymer chains within 4.0 angstrom of bS21: {', '.join(neighbors)}.")


if __name__ == "__main__":
    inspect("3J9M", "AQ", "AA")
    inspect("7QI4", "AQ", "AA", "Az")
    inspect("5MMM", "u", "a")
