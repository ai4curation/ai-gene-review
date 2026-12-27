"""Report DRC7 contacts to N-DRC scaffolds from the deposited human 8J07 coordinates.

From the repository root, run with the SciPy dependency declared in pyproject.toml:
uv run python genes/human/DRC7/DRC7-bioinformatics/contacts.py 8J07.cif.gz
Counts refer to modeled C-alpha positions, using label asym IDs, not binding energies.
"""
import argparse
import gzip
from itertools import chain

from scipy.spatial import cKDTree


def alpha_carbons(filename, chains):
    coords = {asym: [] for asym in chains}
    with gzip.open(filename, "rt") as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                break
        columns = [line.strip()]
        for line in fh:
            if not line.startswith("_atom_site."):
                break
            columns.append(line.strip())
        index = {name.removeprefix("_atom_site."): i for i, name in enumerate(columns)}
        for line in chain([line], fh):
            if line.startswith("#"):
                break
            fields = line.split()
            asym = fields[index["label_asym_id"]]
            if asym in coords and fields[index["label_atom_id"]] == "CA":
                coords[asym].append([float(fields[index[f"Cartn_{ax}"]]) for ax in "xyz"])
    return coords


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates")
    partners = {"B": "DRC1", "EA": "DRC2", "A": "DRC4", "ZB": "DRC4"}
    positions = alpha_carbons(parser.parse_args().coordinates, ["FE", *partners])
    drc7 = cKDTree(positions["FE"])
    for asym, protein in partners.items():
        neighbors = drc7.query_ball_tree(cKDTree(positions[asym]), 8.0)
        print(f"8J07 | DRC7 FE | {protein} {asym} | {sum(map(bool, neighbors))} DRC7 residues"
              f" | {sum(map(len, neighbors))} C-alpha pairs within 8 angstrom")
