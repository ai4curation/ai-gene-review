"""Count unique BRIX1 residue contacts in model 1 of PDB 8FKP at 4.0 Å.

Usage: python contacts.py /path/to/8FKP.cif.gz
Dependencies: Biopython and SciPy. Chain IDs and residue numbers are author IDs.
"""
import argparse
import gzip
from collections import defaultdict
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def count_contacts(path):
    with gzip.open(path, "rt") as handle:
        model = MMCIF2Dict(handle)
    fields = ("group_PDB", "pdbx_PDB_model_num", "auth_asym_id", "type_symbol",
              "occupancy", "auth_seq_id", "pdbx_PDB_ins_code", "Cartn_x", "Cartn_y", "Cartn_z")
    residues = defaultdict(list)
    coordinates = defaultdict(list)
    for group, number, chain, element, occupancy, residue, insertion, x, y, z in zip(
        *(model["_atom_site." + field] for field in fields), strict=True
    ):
        if group != "ATOM" or number != "1" or chain not in {"SO", "L3", "SN", "L1"}:
            continue
        if element in {"H", "D"} or float(occupancy) <= 0:
            continue
        residues[chain].append((residue, insertion))
        coordinates[chain].append((float(x), float(y), float(z)))
    anchor = cKDTree(coordinates["SO"])
    for partner in ("L3", "SN", "L1"):
        neighbors = anchor.query_ball_tree(cKDTree(coordinates[partner]), 4.0)
        pairs = {(residues["SO"][i], residues[partner][j])
                 for i, matches in enumerate(neighbors) for j in matches}
        print(f"SO {partner} {len(pairs)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("structure", type=Path, help="gzipped 8FKP mmCIF from RCSB")
    count_contacts(parser.parse_args().structure)
