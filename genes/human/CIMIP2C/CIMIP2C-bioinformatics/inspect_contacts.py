"""Measure heavy-atom contacts in human respiratory doublet models 7UNG and 8J07."""
import argparse
import gzip
from math import dist

# PDBe SIFTS author-chain assignments for 8J07
contacts_8j07 = [
    (("7A", "GLU", "12", "OE2"), ("8A", "ARG", "367", "NH2")),
    (("7A", "ALA", "34", "O"), ("AZ", "ARG", "221", "NH2")),
]
contacts_7ung = [(("M1", "ALA", "34", "O"), ("AA", "ARG", "221", "NH2"))]


def read_positions(handle, wanted):
    columns = {}
    positions = {}
    for line in handle:
        if line.startswith("_atom_site."):
            field = line.split()[0].removeprefix("_atom_site.")
            columns[field] = len(columns)
        elif line.startswith("ATOM "):
            values = line.split()
            if values[columns["pdbx_PDB_model_num"]] != "1":
                continue
            if values[columns["label_alt_id"]] not in {".", "A"}:
                continue
            atom = tuple(
                values[columns[field]]
                for field in ("auth_asym_id", "auth_comp_id", "auth_seq_id", "auth_atom_id")
            )
            if atom in wanted:
                positions[atom] = tuple(float(values[columns["Cartn_" + axis]]) for axis in "xyz")
                if wanted == positions.keys():
                    return positions
    raise ValueError(f"Missing atoms from model 1: {wanted.difference(positions)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif_gz", help="Deposited mmCIF file in gzip format")
    parser.add_argument("--entry", choices=("7UNG", "8J07"), default="8J07")
    args = parser.parse_args()
    contacts = contacts_7ung if args.entry == "7UNG" else contacts_8j07
    wanted = {atom for pair in contacts for atom in pair}
    with gzip.open(args.cif_gz, "rt") as structure:
        coordinates = read_positions(structure, wanted)
    for first, second in contacts:
        angstroms = dist(coordinates[first], coordinates[second])
        print(f"{' '.join(first)} / {' '.join(second)}: {angstroms:.2f} Å")
