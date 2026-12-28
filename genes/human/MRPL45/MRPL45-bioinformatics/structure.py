"""Identify mL45 contacts from model 1 of the human 6ZM6 mitoribosome."""
import gzip
import hashlib
import io
import sys

import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    mappings = {}
    for pdb in ("3j7y", "3j9m", "5ool", "6zm5", "6zm6", "7qh7"):
        response = requests.get("https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/" + pdb, timeout=30)
        response.raise_for_status()
        mapped, = response.json()[pdb]["UniProt"]["Q9BRJ2"]["mappings"]
        mappings[pdb] = mapped
        summary = requests.get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/summary/" + pdb, timeout=30)
        summary.raise_for_status()
        print(pdb.upper(), "Q9BRJ2", mapped["chain_id"], summary.json()[pdb][0]["title"], sep="\t")
    entry = mappings["6zm6"]
    response = requests.get("https://files.rcsb.org/download/6ZM6.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    print("6ZM6 uncompressed mmCIF SHA-256", hashlib.sha256(raw).hexdigest(), file=sys.stderr)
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
                raise ValueError("mL45 author numbering does not match the PDBe mapping to Q9BRJ2")
        chains.setdefault((chain, names[entity]), []).append(((base, pos, atom), [float(x), float(y), float(z)]))
    target, = (key for key in chains if key[0] == entry["chain_id"])
    atoms = chains.pop(target)
    print(f"6ZM6 model 1: Q9BRJ2 is mL45, author chain {target[0]}, label chain {entry['struct_asym_id']}.")
    (rna_chain, rna_name), = (key for key in chains if key[1] == "16S mitochondrial rRNA")
    rna_atoms = chains[rna_chain, rna_name]
    rna_tree = cKDTree([xyz for _, xyz in rna_atoms])
    for position, atom in (("37", "OG1"), ("49", "NZ")):
        (protein, xyz), = ((key, xyz) for key, xyz in atoms if key[1:] == (position, atom))
        distance, hit = rna_tree.query(xyz)
        rna = " ".join(rna_atoms[hit][0])
        print(f"6ZM6 model 1: mL45 {target[0]} {' '.join(protein)} to 16S rRNA {rna_chain} {rna}, {distance:.2f} angstrom.")


if __name__ == "__main__":
    main()
