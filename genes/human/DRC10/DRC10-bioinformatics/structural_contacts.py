"""Report C-alpha contacts at DRC10 interfaces in the deposited 8J07 model.

Usage: uv run python structural_contacts.py /path/to/8J07.cif.gz
"""
import argparse
import gzip
from itertools import chain

from scipy.spatial import cKDTree


def selected_chains(path):
    """Read the atom-site loop for the selected polymer chains, skipping unrelated atoms."""
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("_atom_site."):
                break
        columns = [line.strip()]
        for line in handle:
            if not line.startswith("_atom_site."):
                break
            columns.append(line.strip())
        positions = {name.split(".")[1]: i for i, name in enumerate(columns)}
        data = {label: [] for label in ("C", "GF", "E", "F", "G", "PE", "HBA")}
        for line in chain([line], handle):
            if line.startswith("#"):
                break
            fields = line.split()
            if fields[positions["label_atom_id"]] != "CA":
                continue
            if fields[positions["label_asym_id"]] in data:
                asym = fields[positions["label_asym_id"]]
                number = int(fields[positions["label_seq_id"]])
                coords = [float(fields[positions["Cartn_" + axis]]) for axis in "xyz"]
                data[asym].append((number, coords))
    return data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates")
    atoms = selected_chains(parser.parse_args().coordinates)
    drc10, drc9 = atoms["C"], atoms["GF"]
    pairs = cKDTree([v for _, v in drc10]).query_ball_tree(cKDTree([v for _, v in drc9]), 8)
    near = [number for (number, _), partners in zip(drc10, pairs) if partners]
    print(f"8J07 | C (DRC10) | GF (DRC9) | {len(near)} DRC10 residues | "
          f"{sum(map(len, pairs))} C-alpha pairs within 8 Å")
    iq = [(number, point) for number, point in drc10 if 400 <= number <= 429]
    iq_tree = cKDTree([v for _, v in iq])
    for label in ("E", "F", "G", "PE", "HBA"):
        partner_tree = cKDTree([v for _, v in atoms[label]])
        contacts = iq_tree.query_ball_tree(partner_tree, 8)
        print(f"8J07 | DRC10 IQ window 400–429 | {label} | "
              f"{sum(map(len, contacts))} C-alpha pairs within 8 Å")
