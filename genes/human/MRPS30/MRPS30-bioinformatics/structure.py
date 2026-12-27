"""Measure mL65 contacts with large-subunit rRNA and mL37 in two human structures."""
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


def atoms(cif, pdb):
    mapping = requests.get(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb.lower()}", timeout=45)
    mapping.raise_for_status()
    segments = mapping.json()[pdb.lower()]["UniProt"]["Q9NP92"]["mappings"]
    target = {(str(row["entity_id"]), row["chain_id"]) for row in segments}
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    groups = {"mL65": [], "16S rRNA": [], "mL37": [], "mRNA": []}
    fields = ("pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
              "auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z").split()
    for model, alt, entity, chain, residue, number, atom, element, x, y, z in zip(
            *(cif["_atom_site." + name] for name in fields)):
        if model != "1" or alt not in {".", "A"} or element in {"H", "D"}:
            continue
        name = names[entity].lower()
        if (entity, chain) in target:
            group = "mL65"
        elif name == "ml37" or "ribosomal protein l37, mitochondrial" in name:
            group = "mL37"
        elif name == "mrna":
            group = "mRNA"
        elif "16s" in name and "rrna" in name:
            group = "16S rRNA"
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
    print(f"{pdb} mL65 {identity(protein[i][0])} to {name} {identity(partner[neighbors[i]][0])}: "
          f"{distances[i]:.2f} Å.")
    pairs = {(atom[:3], partner[j][0][:3]) for atom, xyz in protein for j in tree.query_ball_point(xyz, 4.0)}
    print(f"{pdb} mL65 and {name} have {len(pairs)} distinct residue pairs within 4 Å.")
    if name == "16S rRNA":
        for residue, number, atom_name in (("HIS", 221, "NE2"), ("GLN", 277, "OE1"), ("ARG", 65, "NH1")):
            [(atom, xyz)] = [(a, xyz) for a, xyz in protein if a[1:] == (residue, number, atom_name)]
            distance, j = tree.query(xyz)
            if atom != protein[i][0]:
                print(f"{pdb} mL65 {identity(atom)} to {name} {identity(partner[j][0])}: {distance:.2f} Å.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path, help="Read the two PDBID.cif.gz files from this directory")
    args = parser.parse_args()
    for pdb in ("3J7Y", "7QI4"):
        groups = atoms(coordinates(pdb, args.cif_dir), pdb)
        protein = groups["mL65"]
        if not protein or {a[0] for a, _ in protein} != {"s"}:
            raise ValueError(f"Unexpected mL65 chain in {pdb}")
        partners = ("16S rRNA", "mL37", "mRNA") if pdb == "7QI4" else ("16S rRNA", "mL37")
        for name in partners:
            contacts(pdb, protein, name, groups[name])


if __name__ == "__main__":
    main()
