"""Measure model-1 contacts between LTV1 and 18S rRNA in human pre-40S particles."""

import argparse
import gzip
import hashlib
import io
from pathlib import Path

import numpy as np
import requests
import yaml
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


STATES = {"7WTU": "RRP12-A1 (no CK1)", "7WTZ": "RRP12-B2", "7WU0": "RRP12-B3"}


def chain_atoms(cif, name):
    ids = [eid for eid, desc in zip(cif["_entity.id"], cif["_entity.pdbx_description"])
           if desc.casefold() == name.casefold()]
    entity_id, = ids
    atoms = {key.removeprefix("_atom_site."): values for key, values in cif.items()
             if key.startswith("_atom_site.")}
    rows = [i for i, eid in enumerate(atoms["label_entity_id"])
            if eid == entity_id and atoms["pdbx_PDB_model_num"][i] == "1"
            and atoms["type_symbol"][i] not in {"H", "D"}]
    chain, = {atoms["label_asym_id"][i] for i in rows}
    labels = [(atoms["label_comp_id"][i], int(atoms["label_seq_id"][i]),
               atoms["label_atom_id"][i]) for i in rows]
    xyz = np.array([[float(atoms["Cartn_" + axis][i]) for axis in "xyz"] for i in rows])
    return chain, labels, xyz


def measure(pdb_id, path):
    raw = path.read_bytes()
    cif = MMCIF2Dict(io.StringIO(gzip.decompress(raw).decode()))
    if cif["_entry.id"] != [pdb_id]:
        raise ValueError(f"{path} has entry ID {cif['_entry.id']}")
    protein, plabels, pxyz = chain_atoms(cif, "Protein LTV1 homolog")
    rna, rlabels, rxyz = chain_atoms(cif, "18S rRNA")
    neighbors = cKDTree(rxyz).query_ball_point(pxyz, r=4.0)
    contacts = [(float(np.linalg.norm(pxyz[i] - rxyz[j])), plabels[i], rlabels[j])
                for i, hits in enumerate(neighbors) for j in hits]
    result = {"pdb": pdb_id, "state": STATES[pdb_id], "cif_gz_sha256": hashlib.sha256(raw).hexdigest(),
              "ltv1_chain": protein, "rna_chain": rna, "atom_pair_count": len(contacts),
              "ltv1_residues": sorted({p[1] for _, p, _ in contacts}),
              "rna_residues": sorted({r[1] for _, _, r in contacts})}
    if contacts:
        distance, p, r = min(contacts)
        result["closest_pair"] = {"ltv1": list(p), "rna": list(r), "distance_angstrom": round(distance, 3)}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="Input directory; fetch any missing RCSB mmCIF files here")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.coordinates.mkdir(exist_ok=True, parents=True)
    structures = []
    for pdb_id in STATES:
        path = args.coordinates / f"{pdb_id}.cif.gz"
        if not path.exists():
            response = requests.get(f"https://files.rcsb.org/download/{path.name}", timeout=90)
            response.raise_for_status()
            path.write_bytes(response.content)
        structures.append(measure(pdb_id, path))
    args.output.write_text(yaml.safe_dump({"cutoff_angstrom": 4.0, "structures": structures}, sort_keys=False))


if __name__ == "__main__":
    main()
