"""Recalculate minimum human uS3m-to-RNA distances using the labeled entities in four structures."""
import gzip
import hashlib
import io

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def inspect(pdb):
    resp = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz",timeout=45)
    resp.raise_for_status()
    raw = gzip.decompress(resp.content)
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    desc = {k:v.lower() for k,v in names.items()}
    target = set(k for k,v in desc.items() if "us3m" in v or "ribosomal protein s24, mitochondrial" in v)
    rna = set(k for k,v in desc.items() if "12s" in v or v == "mrna" or "messenger rna" in v)
    if len(target) != 1:
        raise ValueError(f"{pdb}: expected one uS3m entity, found {target}")
    groups = {k:[] for k in target | rna}
    fields = "pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id auth_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for model,alt,entity,chain,res,num,atom,elem,x,y,z in zip(*(cif["_atom_site."+key] for key in fields)):
        if entity not in groups or model != "1" or alt not in (".","A") or elem in ("H","D"):
            continue
        if entity in rna and res not in ("A","C","U","G"):
            continue
        groups[entity].append(((chain,res,num,atom),(float(x),float(y),float(z))))
    protein=groups[target.pop()]
    print(pdb,hashlib.sha256(raw).hexdigest())
    for ent in sorted(rna):
        atoms=groups[ent]
        if not atoms:continue
        tree=cKDTree([coord for _,coord in atoms])
        coords=[coord for _,coord in protein]
        distances,near=tree.query(coords)
        i=int(np.argmin(distances))
        pairs={(protein[k][0][:3],atoms[j][0][:3]) for k,hits in enumerate(tree.query_ball_point(coords,4.0)) for j in hits}
        print(pdb,names[ent],protein[i][0],atoms[near[i]][0],f"{distances[i]:.2f} angstrom; {len(pairs)} residue pairs within 4 angstrom.")


if __name__ == "__main__":
    for pdb in ("3J9M","7QI4","6ZM5","8ANY"):
        inspect(pdb)
