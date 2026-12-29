"""Measure the MTERF4–NSUN4 side-chain contacts and map MTERF4 into PTHR13068."""

import argparse
import gzip
import hashlib
from io import StringIO
from math import dist
from pathlib import Path

import requests
import yaml
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


ASSEMBLY = "https://files.rcsb.org/download/4FZV-assembly1.cif.gz"
FAMILY = "PTHR13068"
ACCESSION = "Q7Z6M4"


def atom_coordinates(cif):
    """Use deposited author chain and residue numbering in biological assembly 1."""
    cols = {key.removeprefix("_atom_site."): values for key, values in cif.items()
            if key.startswith("_atom_site.")}
    atoms = {}
    for i, group in enumerate(cols["group_PDB"]):
        if group != "ATOM" or cols["pdbx_PDB_model_num"][i] != "1" or cols["label_alt_id"][i] not in (".", "A"):
            continue
        key = (cols["auth_asym_id"][i], int(cols["auth_seq_id"][i]),
               cols["auth_comp_id"][i], cols["auth_atom_id"][i])
        if key in atoms:
            raise ValueError(f"Ambiguous atom {key}")
        atoms[key] = tuple(float(cols["Cartn_" + axis][i]) for axis in "xyz")
    return atoms


def measure(raw, database):
    cif = MMCIF2Dict(StringIO(gzip.decompress(raw).decode()))
    atoms = atom_coordinates(cif)
    db = PantherRelease(database)
    if db.manifest()["release"] != "19.0":
        raise ValueError("Expected PANTHER 19.0")
    tree = db.tree(FAMILY)
    leaf, = [node for node in tree.leaves_below(tree.root) if tree.leaf(node).accession == ACCESSION]
    sequence, = [seq for key, seq in db.sequences(FAMILY).items() if key.endswith("UniProtKB=" + ACCESSION)]
    mapping = embed_row(db.alignment(FAMILY)[leaf], sequence)
    if mapping is None:
        raise ValueError("Cannot map the human alignment row onto its full sequence")

    pairs = []
    for glu, arg in [(311, 136), (326, 141)]:
        if sequence[glu - 1] != "E":
            raise ValueError(f"Unexpected reference residue at {glu}")
        candidates = [(dist(atoms["B", glu, "GLU", oxygen], atoms["A", arg, "ARG", nitrogen]), oxygen, nitrogen)
                      for oxygen in ("OE1", "OE2") for nitrogen in ("NH1", "NH2")]
        distance, oxygen, nitrogen = min(candidates)
        column = column_of_position(mapping, glu)
        pairs.append({"mterf4_glu": glu, "oxygen": oxygen, "nsun4_arg": arg, "nitrogen": nitrogen,
                      "distance_angstrom": round(distance, 3),
                      "panther_match_column": column + 1 if column is not None else None})
    return {"assembly": ASSEMBLY, "sha256": hashlib.sha256(raw).hexdigest(), "mterf4_chain": "B",
            "nsun4_chain": "A", "panther_release": "19.0", "family": FAMILY, "accession": ACCESSION,
            "pairs": pairs}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="Local PANTHER 19.0 release database")
    parser.add_argument("--coordinates", type=Path, help="Use a previously downloaded 4FZV assembly 1 mmCIF.gz")
    args = parser.parse_args()
    if args.coordinates:
        raw = args.coordinates.read_bytes()
    else:
        response = requests.get(ASSEMBLY, timeout=45)
        response.raise_for_status()
        raw = response.content
    print(yaml.safe_dump(measure(raw, args.database), sort_keys=False), end="")
