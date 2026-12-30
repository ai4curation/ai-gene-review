"""Report NOP16–rRNA heavy-atom contacts in a downloaded PDB 8FKP mmCIF.gz."""
import gzip
import sys

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main(filename):
    with gzip.open(filename, "rt") as stream:
        record = MMCIF2Dict(stream)
    assert record["_entry.id"] == ["8FKP"]
    atoms = {chain: [] for chain in ("SZ", "L1", "L2", "L3")}
    columns = ("group_PDB", "pdbx_PDB_model_num", "auth_asym_id", "type_symbol",
               "Cartn_x", "Cartn_y", "Cartn_z")
    for group, model, chain, element, x, y, z in zip(
        *(record["_atom_site." + key] for key in columns), strict=True
    ):
        if group == "ATOM" and model == "1" and chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
    for chain, name in (("L1", "5.8S rRNA"), ("L2", "ITS2"), ("L3", "28S rRNA")):
        distances, _ = cKDTree(atoms[chain]).query(atoms["SZ"])
        print(f"8FKP SZ (NOP16) to {chain} ({name}): minimum {min(distances):.2f} Å, "
              f"{sum(distances < 4.0)} NOP16 heavy atoms within 4.0 Å.")


if __name__ == "__main__":
    main(sys.argv[1])
