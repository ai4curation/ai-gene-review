"""Measure human bS16m contacts with 12S rRNA and the bS16m–mS25 iron-sulfur cluster."""
import gzip
import hashlib
import io
from collections import defaultdict
from math import dist

import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def inspect(pdb):
    response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=90)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    print(pdb, "mmCIF sha256", hashlib.sha256(raw).hexdigest())
    names = {k: v.lower() for k, v in zip(cif["_entity.id"], cif["_entity.pdbx_description"])}
    fields = ("pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
              "auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z").split()
    groups = defaultdict(list)
    for model, alt, entity, chain, res, seq, atom, el, x, y, z in zip(*(cif["_atom_site."+f] for f in fields)):
        if model != "1" or alt not in {".", "A"} or el in {"H", "D"}:
            continue
        name = names[entity]
        if "bs16m" in name or "ribosomal protein s16, mitochondrial" in name:
            group = "bS16m"
        elif "ms25" in name or "ribosomal protein s25, mitochondrial" in name:
            group = "mS25"
        elif "12s" in name and "rrna" in name:
            group = "12S"
        elif res == "FES" and el == "FE":
            group = "iron"
        else:
            continue
        groups[group].append(((chain, res, seq, atom), (float(x), float(y), float(z))))
    protein = groups["bS16m"]
    rna = groups["12S"]
    tree = cKDTree([xyz for _, xyz in rna])
    contacts = set()
    for atom, xyz in protein:
        for i in tree.query_ball_point(xyz, 4.0):
            contacts.add((atom[:3], rna[i][0][:3]))
    asn = next(a for a in protein if a[0][1:] == ("ASN", "39", "ND2"))
    distance, i = tree.query(asn[1])
    print(f"{pdb} bS16m {' '.join(asn[0])} to 12S {' '.join(rna[i][0])}: {distance:.2f} Å; "
          f"{len(contacts)} distinct bS16m residue–12S nucleotide pairs within 4 Å.")
    cys = next(a for a in protein if a[0][1:] == ("CYS", "26", "SG"))
    cluster = {atom[:3] for atom, xyz in groups["iron"] if dist(cys[1], xyz) <= 3.0}
    if not cluster:
        print(f"{pdb} has no modeled FES iron within 3 Å of bS16m Cys26 SG.")
        return
    assert len(cluster) == 1
    for iron, xyz in groups["iron"]:
        if iron[:3] not in cluster:
            continue
        for role in ("bS16m", "mS25"):
            for atom, pos in groups[role]:
                if atom[1] == "CYS" and atom[3] == "SG" and dist(pos, xyz) <= 3.0:
                    print(f"{pdb} {role} {' '.join(atom)} to {' '.join(iron)}: {dist(pos,xyz):.2f} Å.")


if __name__ == "__main__":
    for entry in ("3J9M", "7QI4"):
        inspect(entry)
