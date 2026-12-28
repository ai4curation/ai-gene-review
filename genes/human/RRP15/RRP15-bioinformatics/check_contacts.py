"""Count RRP15–28S rRNA heavy-atom contacts in human PDB 8FKQ, model 1."""
import argparse
import gzip

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", help="8FKQ.cif.gz from the Protein Data Bank")
    args = parser.parse_args()
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["8FKQ"]
    entities = dict(zip(data["_entity.id"], data["_entity.pdbx_description"], strict=True))
    chains = {"X": ("24", "NG", "RRP15-like protein"), "C": ("3", "L3", "28S rRNA")}
    fields = ("label_asym_id", "label_entity_id", "auth_asym_id", "pdbx_PDB_model_num",
              "type_symbol", "label_alt_id", "auth_seq_id", "Cartn_x", "Cartn_y", "Cartn_z")
    coords = {chain: [] for chain in chains}
    residues = {chain: [] for chain in chains}
    for chain, entity, author, model, element, alt, pos, x, y, z in zip(
        *(data["_atom_site." + field] for field in fields), strict=True
    ):
        if chain not in chains or model != "1" or element in {"H", "D"} or alt not in {".", "A"}:
            continue
        assert (entity, author, entities[entity]) == chains[chain]
        coords[chain].append((float(x), float(y), float(z)))
        residues[chain].append(pos)
    assert all(coords.values())
    contacts = cKDTree(coords["X"]).query_ball_tree(cKDTree(coords["C"]), 4.0)
    pairs = {(residues["X"][i], residues["C"][j]) for i, neighbors in enumerate(contacts) for j in neighbors}
    print(f"Human pre-60S state A2 contains {len(pairs)} distinct RRP15 (NG)–28S rRNA (L3) "
          "residue pairs with heavy atoms within 4.0 Å.")
    print(f"The interface includes {len({p for p, _ in pairs})} RRP15 residues and "
          f"{len({n for _, n in pairs})} 28S nucleotides.")


if __name__ == "__main__":
    main()
