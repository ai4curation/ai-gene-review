"""Reproduce the four eL8 junction distances from 3JCS and 5T2A mmCIF files."""
import argparse
import csv
import gzip
import math
import sys
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict


# Each atom is specified by author chain, author residue name and number, and atom name.
PAIRS = {
    "3JCS": [
        ("G ARG 172 NH2", "7 G 168 OP1"),
        ("G ARG 270 NH2", "1 A 5 O2'"),
    ],
    "5T2A": [
        ("v ARG 172 NH2", "C G 258 OP1"),
        ("v ARG 270 NH2", "A G 4 N2"),
    ],
}


def measure(entry, path):
    with gzip.open(path, "rt") as handle:
        cif = MMCIF2Dict(handle)
    if cif["_entry.id"] != [entry]:
        raise ValueError(f"Expected {entry} in {path}")
    pairs = PAIRS[entry]
    wanted = {atom for pair in pairs for atom in pair}
    fields = ("auth_asym_id", "auth_comp_id", "auth_seq_id", "auth_atom_id",
              "label_seq_id", "Cartn_x", "Cartn_y", "Cartn_z", "pdbx_PDB_model_num", "occupancy")
    positions = {}
    for row in zip(*(cif[f"_atom_site.{field}"] for field in fields), strict=True):
        atom = " ".join(row[:4])
        if atom in wanted and row[8] == "1" and float(row[9]) > 0:
            if atom in positions:
                raise ValueError(f"Ambiguous atom in {entry}: {atom}")
            positions[atom] = (row[4], row[5:8])
    if missing := wanted - positions.keys():
        raise ValueError(f"Missing atoms in {entry}: {sorted(missing)}")
    for protein, rna in pairs:
        protein_label, protein_xyz = positions[protein]
        rna_label, rna_xyz = positions[rna]
        distance = math.dist(map(float, protein_xyz), map(float, rna_xyz))
        yield [entry, protein, rna, f"{distance:.2f}", protein_label, rna_label,
               *protein_xyz, *rna_xyz]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif_3jcs", type=Path, help="3JCS.cif.gz from RCSB")
    parser.add_argument("cif_5t2a", type=Path, help="5T2A.cif.gz from RCSB")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["pdb", "protein_auth_atom", "rna_auth_atom", "distance_angstrom",
                     "protein_label_seq_id", "rna_label_seq_id", "protein_x", "protein_y",
                     "protein_z", "rna_x", "rna_y", "rna_z"])
    writer.writerows(measure("3JCS", args.cif_3jcs))
    writer.writerows(measure("5T2A", args.cif_5t2a))


if __name__ == "__main__":
    main()
