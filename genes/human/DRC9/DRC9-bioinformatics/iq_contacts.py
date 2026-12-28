"""Count modeled C-alpha contacts to the DRC9 IQ domain in human structure 8J07.

From the repository environment, run python iq_contacts.py 8J07.cif.gz.
The IQ-region bounds refer to the canonical Q9H095 sequence, which maps
one-to-one onto label_seq_id in polymer chain GF of 8J07.
"""
import argparse
import gzip
from io import StringIO
from itertools import chain, takewhile
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


PROTEINS = {
    "Dynein regulatory complex protein 9": "DRC9",
    "Dynein regulatory complex protein 8": "DRC8",
    "Calmodulin-1": "CALM1",
}


def read_loop(first_header, handle):
    """Parse one metadata loop from the deposited mmCIF."""
    lines = takewhile(lambda line: not line.startswith("#"), handle)
    return MMCIF2Dict(StringIO("data_8j07\nloop_\n" + first_header + "".join(lines)))


def read_coordinates(path):
    entities = {}
    proteins = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("_entity.id"):
                data = read_loop(line, handle)
                for entity, description in zip(data["_entity.id"], data["_entity.pdbx_description"]):
                    if description in PROTEINS:
                        entities[entity] = PROTEINS[description]
            elif line.startswith("_struct_asym.id"):
                data = read_loop(line, handle)
                for label, entity in zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]):
                    if entity in entities:
                        proteins[label] = entities[entity]
            elif line.startswith("_atom_site."):
                break
        else:
            raise ValueError("Missing atom_site loop")

        if set(proteins.values()) != set(PROTEINS.values()):
            raise ValueError("Missing DRC9, DRC8 or CALM1 from the entity-to-chain mapping")
        if [label for label, name in proteins.items() if name == "DRC9"] != ["GF"]:
            raise ValueError("Expected the 8J07 DRC9 residue mapping on chain GF")
        positions = {label: [] for label in proteins}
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
    return positions, proteins


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path)
    atoms, proteins = read_coordinates(parser.parse_args().coordinates)
    iq = cKDTree(atoms["GF"])
    for label, name in proteins.items():
        if name == "DRC9":
            continue
        neighbors = iq.query_ball_tree(cKDTree(atoms[label]), r=8)
        pairs = sum(len(row) for row in neighbors)
        print(f"8J07 | DRC9 GF 393–422 | {name} {label} | {pairs} C-alpha pairs within 8 Å")


if __name__ == "__main__":
    main()
