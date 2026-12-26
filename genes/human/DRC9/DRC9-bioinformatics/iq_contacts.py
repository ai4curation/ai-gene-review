"""Count modeled C-alpha contacts to the DRC9 IQ domain in human structure 8J07.

Run with the deposited mmCIF file, e.g. python iq_contacts.py 8J07.cif.gz.
The IQ-region bounds refer to the canonical Q9H095 sequence, which maps
one-to-one onto label_seq_id in polymer chain GF of 8J07.
"""
import argparse
import gzip
from itertools import chain
from pathlib import Path

from scipy.spatial import cKDTree


PARTNERS = {"E": "DRC8", "F": "DRC8", "G": "DRC8", "PE": "DRC8", "HBA": "CALM1"}


def read_coordinates(path):
    positions = {label: [] for label in ("GF", *PARTNERS)}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("_atom_site."):
                break
        else:
            raise ValueError("Missing atom_site loop")
        headers = []
        for line in chain([line], handle):
            if not line.startswith("_atom_site."):
                break
            headers.append(line.strip().split(".", 1)[1])
        atom, asym, residue, x, y, z = map(
            headers.index, ("label_atom_id", "label_asym_id", "label_seq_id", "Cartn_x", "Cartn_y", "Cartn_z")
        )
        for line in chain([line], handle):
            if line.startswith("#"):
                break
            fields = line.split()
            label = fields[asym]
            if label not in positions or fields[atom] != "CA":
                continue
            if label == "GF" and not 393 <= int(fields[residue]) <= 422:
                continue
            positions[label].append(tuple(float(fields[col]) for col in (x, y, z)))
    for label, coords in positions.items():
        if not coords:
            raise ValueError(f"No coordinates found for expected chain {label}")
    return positions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path)
    atoms = read_coordinates(parser.parse_args().coordinates)
    iq = cKDTree(atoms["GF"])
    for label, name in PARTNERS.items():
        neighbors = iq.query_ball_tree(cKDTree(atoms[label]), r=8)
        pairs = sum(len(row) for row in neighbors)
        print(f"8J07 | DRC9 GF 393–422 | {name} {label} | {pairs} C-alpha pairs within 8 Å")


if __name__ == "__main__":
    main()
