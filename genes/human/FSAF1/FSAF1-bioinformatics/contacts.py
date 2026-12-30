"""Print the FSAF1 contact table for the deposited human pre-A1 structures."""

import argparse
import gzip
from typing import NamedTuple

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


class Atom(NamedTuple):
    xyz: tuple[float, float, float]
    residue: tuple[str, str]
    name: str


def contact_rows(path, entry):
    with gzip.open(path, "rt") as stream:
        cif = MMCIF2Dict(stream)
    if cif["_entry.id"][0].upper() != entry:
        raise ValueError(f"Expected {entry} in {path}")

    chains = {chain: [] for chain in ("NE", "L1", "L2", "SL")}
    fields = (
        "pdbx_PDB_model_num", "group_PDB", "auth_asym_id", "type_symbol",
        "occupancy", "auth_comp_id", "auth_seq_id", "pdbx_PDB_ins_code",
        "auth_atom_id", "Cartn_x", "Cartn_y", "Cartn_z",
    )
    for record in zip(*(cif["_atom_site." + field] for field in fields), strict=True):
        model, group, chain, element, occupancy, comp, seq, ins, name, x, y, z = record
        if model != "1" or group != "ATOM" or chain not in chains:
            continue
        if element in {"H", "D"} or float(occupancy) <= 0:
            continue
        if chain in {"L1", "L2"} and comp not in {"A", "C", "G", "U"}:
            continue
        insertion = "" if ins in {".", "?"} else ins
        chains[chain].append(Atom((float(x), float(y), float(z)), (seq, insertion),
                                  f"{comp}{seq}{insertion}:{name}"))

    for chain, atoms in chains.items():
        if not atoms:
            raise ValueError(f"{entry}: no eligible atoms for author chain {chain}")
    protein = chains["NE"]
    tree = cKDTree([atom.xyz for atom in protein])
    for chain in ("L1", "L2", "SL"):
        partner = chains[chain]
        distances, indices = tree.query([atom.xyz for atom in partner])
        nearest = distances.argmin()
        residues = {atom.residue for atom, distance in zip(partner, distances, strict=True)
                    if distance <= 4.0}
        yield (f"{entry} | {chain} | {protein[indices[nearest]].name} | {partner[nearest].name} | "
               f"{distances[nearest]:.2f} | {len(residues)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pre_a1", help="7MQ8.cif.gz")
    parser.add_argument("pre_a1_star", help="7MQ9.cif.gz")
    args = parser.parse_args()
    rows = [*contact_rows(args.pre_a1, "7MQ8"), *contact_rows(args.pre_a1_star, "7MQ9")]
    print("PDB | Partner chain | FSAF1 atom | Partner atom | Minimum distance (Å) | Partner residues within 4.0 Å")
    print("--- | --- | --- | --- | --- | ---")
    print(*rows, sep="\n")
