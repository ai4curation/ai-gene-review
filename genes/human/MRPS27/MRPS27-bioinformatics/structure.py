"""Identify mS27 contacts from model 1 of the human 3J9M mitoribosome."""
import gzip
import hashlib
import io
import sys

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    mapping = requests.get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/3j9m", timeout=30)
    mapping.raise_for_status()
    proteins = mapping.json()["3j9m"]["UniProt"]
    entry, = proteins["Q92552"]["mappings"]
    partners = {m["chain_id"]: accession for accession in ("Q9Y676", "P82914", "P82930", "P49406")
                for m in proteins[accession]["mappings"]}
    response = requests.get("https://files.rcsb.org/download/3J9M.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    print("3J9M uncompressed mmCIF SHA-256", hashlib.sha256(raw).hexdigest(), file=sys.stderr)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    polymer = set(cif["_entity_poly.entity_id"])
    cols = ["pdbx_PDB_model_num", "label_alt_id", "type_symbol", "auth_asym_id", "label_asym_id",
            "label_entity_id", "label_seq_id", "auth_seq_id", "label_comp_id", "label_atom_id",
            "Cartn_x", "Cartn_y", "Cartn_z"]
    chains = {}
    for model, alt, element, chain, label_chain, entity, label_seq, pos, base, atom, x, y, z in zip(
            *(cif["_atom_site." + k] for k in cols)):
        if model != "1" or alt not in (".", "A") or entity not in polymer or element in ("H", "D"):
            continue
        if chain == entry["chain_id"]:
            if (label_chain != entry["struct_asym_id"] or entity != str(entry["entity_id"])
                    or int(label_seq) - entry["start"]["residue_number"] + entry["unp_start"] != int(pos)):
                raise ValueError("mS27 author numbering does not match the PDBe mapping to Q92552")
        chains.setdefault((chain, names[entity]), []).append(((base, pos, atom), [float(x), float(y), float(z)]))
    target, = (key for key in chains if key[0] == entry["chain_id"])
    atoms = chains.pop(target)
    print(f"3J9M model 1: Q92552 is mS27, author chain {target[0]}, label chain {entry['struct_asym_id']}.")
    tree = cKDTree([xyz for name, xyz in atoms])
    neighbors = []
    for (chain, name), partner in sorted(chains.items()):
        xyz = [v for _, v in partner]
        distances, hits = tree.query(xyz)
        j = int(np.argmin(distances))
        if partners.get(chain) == "P49406":
            print(f"3J9M model 1: P49406 is {name}, author chain {chain}.")
        if chain in partners:
            protein_atom = " ".join(atoms[hits[j]][0])
            partner_atom = " ".join(partner[j][0])
            print(f"3J9M model 1: Q92552 {target[0]} {protein_atom} to {partners[chain]} "
                  f"{chain} {partner_atom}, minimum heavy-atom distance {distances[j]:.2f} angstrom.")
        if distances[j] > 4.0:
            continue
        neighbors.append(f"{name} ({chain})")
        if name != "12S rRNA":
            continue
        rna = cKDTree(xyz)
        for residue in ["103", "392"]:
            indices = [i for i, (label, _) in enumerate(atoms) if label[1] == residue]
            distances, hits = rna.query([atoms[i][1] for i in indices])
            i = int(np.argmin(distances))
            protein_atom = " ".join(atoms[indices[i]][0])
            rna_atom = " ".join(partner[hits[i]][0])
            print(f"3J9M model 1: mS27 {target[0]} {protein_atom} to 12S rRNA {chain} {rna_atom}, {distances[i]:.2f} angstrom.")
    print("Polymer chains within 4.0 angstrom of mS27: " + ", ".join(neighbors) + ".")


if __name__ == "__main__":
    main()
