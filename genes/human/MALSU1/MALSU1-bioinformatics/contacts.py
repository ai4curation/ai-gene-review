"""Print the closest modeled heavy-atom contact of MALSU1 to each partner in 5OOL."""
import argparse
import csv
import gzip
import hashlib
import io
from pathlib import Path
import sys

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def coordinates(local):
    if local:
        compressed = Path(local).read_bytes()
    else:
        response = requests.get("https://files.rcsb.org/download/5OOL.cif.gz", timeout=60)
        response.raise_for_status()
        compressed = response.content
    raw = gzip.decompress(compressed)
    print("5OOL mmCIF SHA256", hashlib.sha256(raw).hexdigest(), file=sys.stderr)
    return MMCIF2Dict(io.StringIO(raw.decode()))


def measure(cif):
    columns = {key.removeprefix("_atom_site."): values for key, values in cif.items()
               if key.startswith("_atom_site.")}
    chains = {"BB": "54", "J": "10", "CB": "55", "DB": "56"}
    atoms = {chain: [] for chain in chains}
    for i, chain in enumerate(columns["label_asym_id"]):
        if chain not in chains or columns["label_seq_id"][i] == ".":
            continue
        if columns["pdbx_PDB_model_num"][i] != "1" or columns["label_alt_id"][i] not in (".", "A"):
            continue
        if columns["type_symbol"][i] in ("H", "D"):
            continue
        if columns["label_entity_id"][i] != chains[chain]:
            raise ValueError(f"Unexpected polymer entity for label chain {chain}")
        label = " ".join(columns[field][i] for field in ("auth_comp_id", "auth_seq_id", "auth_atom_id"))
        position = [float(columns[f"Cartn_{axis}"][i]) for axis in "xyz"]
        atoms[chain].append((label, position))
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["model", "MALSU1 label chain BB", "partner", "partner label chain", "partner atom", "distance in angstroms"])
    query = [pos for _, pos in atoms["BB"]]
    for chain, name in [("J", "uL14m"), ("CB", "MIEF1 microprotein"), ("DB", "mt-ACP")]:
        tree = cKDTree([pos for _, pos in atoms[chain]])
        distances, neighbors = tree.query(query)
        i = int(np.argmin(distances))
        partner = atoms[chain][neighbors[i]][0]
        writer.writerow(["5OOL model 1", atoms["BB"][i][0], name, chain, partner, f"{distances[i]:.2f}"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coordinates", help="local 5OOL.cif.gz")
    measure(coordinates(parser.parse_args().coordinates))
