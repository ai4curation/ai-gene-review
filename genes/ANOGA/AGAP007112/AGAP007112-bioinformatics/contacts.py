"""Count Nop7 and 25S rRNA positions in contact in the yeast 6ELZ model."""

import argparse
import gzip
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def interfacial_positions(structure: Path) -> tuple[set[int], set[int]]:
    """Return unique polymer label_seq_id values on each side of the interface."""
    with gzip.open(structure, "rt") as stream:
        model = MMCIF2Dict(stream)
    if model["_entry.id"] != ["6ELZ"]:
        raise ValueError("Expected the PDB 6ELZ asymmetric unit")

    entities = {"MA": "39", "A": "1"}  # Nop7 and 25S rRNA, respectively
    coordinates = {chain: [] for chain in entities}
    positions = {chain: [] for chain in entities}
    fields = (
        "pdbx_PDB_model_num", "label_asym_id", "label_entity_id", "type_symbol",
        "occupancy", "label_seq_id", "Cartn_x", "Cartn_y", "Cartn_z",
    )
    columns = [model["_atom_site." + field] for field in fields]
    for number, chain, entity, element, occupancy, sequence_id, x, y, z in zip(*columns, strict=True):
        if number != "1" or entities.get(chain) != entity:
            continue
        if element in {"H", "D"} or float(occupancy) <= 0:
            continue
        coordinates[chain].append((float(x), float(y), float(z)))
        positions[chain].append(int(sequence_id))
    if not all(positions.values()):
        raise ValueError("Missing polymer coordinates for Nop7 or 25S rRNA")

    protein = cKDTree(coordinates["MA"])
    rna = cKDTree(coordinates["A"])
    neighbors = protein.query_ball_tree(rna, r=4.0)
    contacted_protein = {positions["MA"][i] for i, hits in enumerate(neighbors) if hits}
    contacted_rna = {positions["A"][j] for hits in neighbors for j in hits}
    return contacted_protein, contacted_rna


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("structure", type=Path, help="gzipped 6ELZ mmCIF file")
    protein, rna = interfacial_positions(parser.parse_args().structure)
    print(f"In yeast 6ELZ model 1, {len(protein)} distinct Nop7 residues and "
          f"{len(rna)} distinct 25S rRNA nucleotides have a partner atom within 4.0 Å.")
