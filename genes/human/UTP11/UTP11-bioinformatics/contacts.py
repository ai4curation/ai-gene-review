"""Measure protein–RNA contacts in model 1 of 7MQA (Biopython, NumPy, SciPy)."""
import argparse
import gzip
from collections import defaultdict

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def contacts(path):
    with gzip.open(path, "rt") as stream:
        cif = MMCIF2Dict(stream)
    if cif["_entry.id"][0].upper() != "7MQA":
        raise ValueError("Expected the deposited 7MQA structure")
    descriptions = dict(zip(cif["_entity.pdbx_description"], cif["_entity.id"], strict=True))
    rnas = [("5'ETS rRNA", "5′ external transcribed spacer"), ("18S rRNA", "18S rRNA"), ("U3 snoRNA", "U3 snoRNA")]
    protein_id = descriptions['Probable U3 small nucleolar RNA-associated protein 11']
    selected = {protein_id, *(descriptions[name] for name, _ in rnas)}
    atoms = defaultdict(list)
    keys = ["pdbx_PDB_model_num", "type_symbol", "label_entity_id",
            "auth_asym_id", "auth_seq_id", "auth_comp_id", "auth_atom_id",
            "pdbx_PDB_ins_code", "Cartn_x", "Cartn_y", "Cartn_z"]
    for model, element, entity, chain, seq, comp, atom, ins, x, y, z in zip(
        *(cif["_atom_site." + key] for key in keys), strict=True
    ):
        if model == "1" and element not in {"D", "H"} and entity in selected:
            atoms[entity].append(((chain, seq, ins), f"{chain} {comp}{seq} {atom}", (float(x), float(y), float(z))))
    protein = atoms[protein_id]
    index = cKDTree([xyz for _, _, xyz in protein])
    for name, label in rnas:
        rna = atoms[descriptions[name]]
        distance, nearest = index.query([xyz for _, _, xyz in rna])
        residues = {res for (res, _, _), dist in zip(rna, distance, strict=True) if dist <= 4.0}
        closest = np.argmin(distance)
        print(f"{label}\t{len(residues)}\t{protein[nearest[closest]][1]}\t{rna[closest][1]}\t{distance[closest]:.2f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif_gz", help="Path to 7MQA.cif.gz")
    contacts(parser.parse_args().cif_gz)
