"""Identify mS35 contacts from model 1 of the human 3J9M mitoribosome."""

import gzip
import hashlib
import io
import sys

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    mapping = requests.get(
        "https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/3j9m", timeout=30
    )
    mapping.raise_for_status()
    (entry,) = mapping.json()["3j9m"]["UniProt"]["P82673"]["mappings"]
    response = requests.get("https://files.rcsb.org/download/3J9M.cif.gz", timeout=60)
    response.raise_for_status()
    raw = gzip.decompress(response.content)
    print(
        "3J9M uncompressed mmCIF SHA-256",
        hashlib.sha256(raw).hexdigest(),
        file=sys.stderr,
    )
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    polymer = set(cif["_entity_poly.entity_id"])
    cols = [
        "pdbx_PDB_model_num",
        "label_alt_id",
        "type_symbol",
        "auth_asym_id",
        "label_asym_id",
        "label_entity_id",
        "label_seq_id",
        "auth_seq_id",
        "label_comp_id",
        "label_atom_id",
        "Cartn_x",
        "Cartn_y",
        "Cartn_z",
    ]
    chains = {}
    for (
        model,
        alt,
        element,
        chain,
        label_chain,
        entity,
        label_seq,
        pos,
        base,
        atom,
        x,
        y,
        z,
    ) in zip(*(cif["_atom_site." + k] for k in cols)):
        if (
            model != "1"
            or alt not in (".", "A")
            or entity not in polymer
            or element in ("H", "D")
        ):
            continue
        if chain == entry["chain_id"]:
            if (
                label_chain != entry["struct_asym_id"]
                or entity != str(entry["entity_id"])
                or int(label_seq)
                - entry["start"]["residue_number"]
                + entry["unp_start"]
                != int(pos)
            ):
                raise ValueError(
                    "mS35 author numbering does not match the PDBe mapping to P82673"
                )
        chains.setdefault((chain, names[entity]), []).append(
            ((base, pos, atom), [float(x), float(y), float(z)])
        )
    (target,) = (key for key in chains if key[0] == entry["chain_id"])
    atoms = chains.pop(target)
    print(
        f"3J9M model 1: P82673 is mS35, author chain {target[0]}, label chain {entry['struct_asym_id']}."
    )
    tree = cKDTree([xyz for name, xyz in atoms])
    neighbors = []
    for (chain, name), partner in sorted(chains.items()):
        xyz = [v for _, v in partner]
        if min(tree.query(xyz)[0]) > 4.0:
            continue
        neighbors.append(f"{name} ({chain})")
        if chain != "AX":
            continue
        partner_tree = cKDTree(xyz)
        distances, indices = tree.query(xyz)
        j = int(np.argmin(distances))
        left = " ".join(atoms[indices[j]][0])
        right = " ".join(partner[j][0])
        pairs = {
            (atoms[i][0][1], partner[k][0][1])
            for i, contact_indices in enumerate(tree.query_ball_tree(partner_tree, 4.0))
            for k in contact_indices
        }
        print(
            f"3J9M model 1: mS35 {target[0]} {left} to {name} {chain} {right}: {distances[j]:.2f} angstrom; {len(pairs)} residue pairs within 4.0 angstrom."
        )
    print("Polymer chains within 4.0 angstrom of mS35: " + ", ".join(neighbors) + ".")


if __name__ == "__main__":
    main()
