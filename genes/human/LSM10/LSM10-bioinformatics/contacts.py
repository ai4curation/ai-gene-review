"""Count model-1 heavy-atom contacts between named entities in deposited structures."""
import argparse
import csv
import gzip
import io
from pathlib import Path
import sys

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import numpy as np
import requests
from scipy.spatial import cKDTree

URL = "https://files.rcsb.org/download/{pdb}.cif.gz"


def read_structure(pdb, coordinates):
    if coordinates is None:
        response = requests.get(URL.format(pdb=pdb), timeout=45)
        response.raise_for_status()
        packed = response.content
    else:
        packed = (coordinates / f"{pdb}.cif.gz").read_bytes()
    with gzip.open(io.BytesIO(packed), "rt") as stream:
        model = MMCIF2Dict(stream)
    if model["_entry.id"][0].upper() != pdb.upper():
        raise ValueError(f"Unexpected entry for {pdb}")
    return model


def chain_atoms(model, description):
    names = dict(zip(model["_entity.id"], model["_entity.pdbx_description"], strict=True))
    chains = [chain for chain, entity in zip(model["_struct_asym.id"], model["_struct_asym.entity_id"], strict=True)
              if names[entity] == description]
    if len(chains) != 1:
        raise ValueError(f"{description!r} must identify one chain, found {chains}")
    chain = chains[0]
    columns = ["label_asym_id", "pdbx_PDB_model_num", "type_symbol", "label_comp_id", "auth_seq_id",
               "label_atom_id", "Cartn_x", "Cartn_y", "Cartn_z"]
    coords, identities = [], []
    for ch, number, element, residue, position, atom, x, y, z in zip(
        *(model[f"_atom_site.{column}"] for column in columns), strict=True
    ):
        if ch == chain and number == "1" and element not in {"H", "D"}:
            coords.append((float(x), float(y), float(z)))
            identities.append((f"{residue} {position}", atom))
    if not coords:
        raise ValueError(f"No heavy atoms for {description} in model 1")
    return chain, np.array(coords), identities


def contact_row(model, entry, cutoff):
    chain_a, xyz_a, ids_a = chain_atoms(model, entry["gene entity"])
    chain_b, xyz_b, ids_b = chain_atoms(model, entry["partner entity"])
    neighbors = cKDTree(xyz_b).query_ball_point(xyz_a, cutoff)
    count = sum(map(len, neighbors))
    closest = ["", "", "", "", ""]
    if count:
        distance, a, b = min((np.linalg.norm(xyz_a[i] - xyz_b[j]), ids_a[i], ids_b[j])
                             for i, nearby in enumerate(neighbors) for j in nearby)
        closest = [*a, *b, f"{distance:.3f}"]
    return [entry["PDB"], entry["gene"], chain_a, entry["partner"], chain_b, count, *closest]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path, help="TSV of PDB entries and deposited entity descriptions")
    parser.add_argument("--coordinates", type=Path, help="Read local PDB.cif.gz files instead of fetching from RCSB")
    parser.add_argument("--cutoff", type=float, default=4.0, help="Inclusive distance in angstroms")
    args = parser.parse_args()
    if not np.isfinite(args.cutoff) or args.cutoff <= 0:
        parser.error("The cutoff must be positive and finite")
    with args.pairs.open() as stream:
        entries = list(csv.DictReader(stream, delimiter="\t"))
    models = {pdb: read_structure(pdb, args.coordinates) for pdb in dict.fromkeys(e["PDB"] for e in entries)}
    rows = [contact_row(models[e["PDB"]], e, args.cutoff) for e in entries]
    print("# Source: PDB coordinate files at https://files.rcsb.org/download/{PDB}.cif.gz")
    print(f"# Count of nonhydrogen atom pairs at or below {args.cutoff:g} angstroms. Closest distance is in angstroms. Chains are label_asym_id.")
    print("# Residue numbers are auth_seq_id. RNA entity labels refer to the deposited precursor substrates.")
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["PDB", "gene", "gene chain", "partner", "partner chain", f"atom pairs within {args.cutoff:g} A",
                     "gene residue", "gene atom", "partner residue", "partner atom", "closest distance (A)"])
    writer.writerows(rows)


if __name__ == "__main__":
    main()
