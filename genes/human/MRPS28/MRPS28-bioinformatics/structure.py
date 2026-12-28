"""Measure the interfaces of human bS1m in two deposited mitochondrial ribosomes."""
import gzip
import hashlib
import io
from collections import defaultdict

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import requests
from scipy.spatial import cKDTree


def inspect(pdb):
    response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    polymers = set(cif["_entity_poly.entity_id"])
    fields = ("pdbx_PDB_model_num", "label_alt_id", "type_symbol", "label_entity_id",
              "auth_asym_id", "auth_comp_id", "auth_seq_id", "auth_atom_id", "Cartn_x", "Cartn_y", "Cartn_z")
    chains = defaultdict(list)
    for model, alt, element, entity, chain, res, pos, atom, x, y, z in zip(*(cif["_atom_site."+f] for f in fields)):
        if model == "1" and alt in (".", "A") and element not in ("H", "D") and entity in polymers:
            chains[chain, names[entity]].append(((res, pos, atom), (float(x), float(y), float(z))))
    key, = [key for key in chains if key[0] == "AW" and ("S28" in key[1] or "bS1m" in key[1])]
    protein = chains.pop(key)
    tree = cKDTree([xyz for _, xyz in protein])
    print(f"{pdb} model 1, bS1m author chain AW, uncompressed mmCIF SHA-256 {hashlib.sha256(raw).hexdigest()}.")
    neighbors = []
    for (chain, name), partner in sorted(chains.items()):
        xyz = [v for _, v in partner]
        distances, nearest = tree.query(xyz)
        j = distances.argmin()
        if distances[j] <= 4.0:
            neighbors.append(f"{name} ({chain})")
        if chain in ("AA", "Az") and "RNA" in name.upper():
            hits = tree.query_ball_tree(cKDTree(xyz), 4.0)
            pairs = {(protein[i][0][1], partner[k][0][1]) for i, group in enumerate(hits) for k in group}
            print(f"{pdb} AW to {name} ({chain}): {len(pairs)} residue pairs within 4.0 angstrom; "
                  f"nearest {' '.join(protein[nearest[j]][0])} to {' '.join(partner[j][0])}, {distances[j]:.2f} angstrom.")
    print(f"{pdb} polymer neighbors of AW within 4.0 angstrom: {', '.join(neighbors)}.")


if __name__ == "__main__":
    for pdb_id in ("3J9M", "7QI4"):
        inspect(pdb_id)
