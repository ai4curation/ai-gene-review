"""Measure human MTG1 side-chain contacts to the GTP analogue in 8PK0."""
import argparse
import csv
import gzip
import hashlib
import io
from math import dist
from pathlib import Path
import sys

import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def measure(cif):
    sites = {key[11:]: values for key, values in cif.items() if key.startswith("_atom_site.")}
    residues = {"86": "ASP", "156": "LYS", "157": "SER"}
    side_chains = {position: [] for position in residues}
    ligand = []
    for i, chain in enumerate(sites["auth_asym_id"]):
        if chain != "z" or sites["pdbx_PDB_model_num"][i] != "1" or sites["label_alt_id"][i] not in (".", "A"):
            continue
        if sites["type_symbol"][i] in ("H", "D"):
            continue
        pos = sites["auth_seq_id"][i]
        name = sites["auth_comp_id"][i]
        atom = sites["auth_atom_id"][i]
        if pos == "401" and name == "GNP":
            group = ligand
        elif pos in residues and name == residues[pos] and atom not in ("N", "O", "C", "CA", "OXT"):
            group = side_chains[pos]
        else:
            continue
        group.append((atom, [float(sites["Cartn_" + axis][i]) for axis in "xyz"]))
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["structure", "model", "MTG1 side chain", "ligand atom", "distance"])
    for pos, atoms in side_chains.items():
        distance, atom, ligand_atom = min((dist(x, y), a, b) for a, x in atoms for b, y in ligand)
        writer.writerow(["PDB:8PK0", "model 1", f"MTG1 chain z {residues[pos].title()}{pos} {atom}",
                         f"GNP chain z 401 {ligand_atom}", f"{distance:.2f} angstrom"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coordinates", type=Path, help="local gzipped 8PK0 mmCIF")
    args = parser.parse_args()
    if args.coordinates:
        compressed = args.coordinates.read_bytes()
    else:
        response = requests.get("https://files.rcsb.org/download/8PK0.cif.gz", timeout=60)
        response.raise_for_status()
        compressed = response.content
    raw = gzip.decompress(compressed)
    print("8PK0 mmCIF SHA256", hashlib.sha256(raw).hexdigest(), file=sys.stderr)
    measure(MMCIF2Dict(io.StringIO(raw.decode())))
