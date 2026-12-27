"""Check modeled rRNA and mRNA contacts of human mS23 in 3J9M and 7QI4."""
import gzip
import hashlib
import io

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def inspect(pdb):
    reply = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=45)
    reply.raise_for_status()
    raw = gzip.decompress(reply.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    print(pdb, "mmCIF sha256", hashlib.sha256(raw).hexdigest())
    fields = "pdbx_PDB_model_num label_alt_id auth_asym_id auth_comp_id auth_seq_id auth_atom_id type_symbol group_PDB Cartn_x Cartn_y Cartn_z".split()
    groups = {chain: [] for chain in ("AS", "AA", "Az", "AB")}
    for model, alt, chain, residue, number, atom, element, group, x, y, z in zip(*(cif["_atom_site." + k] for k in fields)):
        if model != "1" or alt not in (".", "A") or element in ("D", "H") or chain not in groups:
            continue
        if chain in ("AS", "AB") and group != "ATOM":
            continue
        if chain in ("AA", "Az") and residue not in ("A", "U", "G", "C"):
            continue
        groups[chain].append(((residue, number, atom), (float(x), float(y), float(z))))
    protein = groups["AS"]
    coordinates = {chain: dict(atoms) for chain, atoms in groups.items()}
    def distance(atom1, chain, atom2):
        return np.linalg.norm(np.subtract(coordinates["AS"][atom1], coordinates[chain][atom2]))

    pro = [(distance(atom, "AB", ("THR", "233", "O")), atom) for atom in coordinates["AS"] if atom[:2] == ("PRO", "40")]
    d, atom = min(pro)
    print(f"{pdb} mS23 {atom[0]} {atom[1]} {atom[2]} to uS2m THR 233 O: {d:.2f} angstrom.")
    if pdb == "3J9M":
        d = distance(("ARG", "48", "NH2"), "AA", ("A", "1283", "O4'"))
        print(f"{pdb} mS23 ARG 48 NH2 to 12S A 1283 O4': {d:.2f} angstrom.")
    for chain, name in (("AA", "12S rRNA"), ("Az", "mRNA")):
        rna = groups[chain]
        if not rna:
            print(f"{pdb} no modeled canonical nucleotides in {name} chain {chain}.")
            continue
        tree = cKDTree([pos for _, pos in rna])
        coords = [pos for _, pos in protein]
        ds, indices = tree.query(coords)
        i = int(np.argmin(ds))
        pairs = {(protein[k][0][1], rna[j][0][1]) for k, hits in enumerate(tree.query_ball_point(coords, 4.0)) for j in hits}
        print(f"{pdb} mS23 AS to {name} {chain}: nearest {' '.join(protein[i][0])} to {' '.join(rna[indices[i]][0])}, {ds[i]:.2f} angstrom; {len(pairs)} residue pairs within 4 angstrom.")


if __name__ == "__main__":
    for accession in ("3J9M", "7QI4"):
        inspect(accession)
