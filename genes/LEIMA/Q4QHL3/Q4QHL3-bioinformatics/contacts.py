"""Report the closest eL33 heavy-atom contact to each LSU RNA within 4 Å in 8OVJ."""
import gzip
import sys
from collections import defaultdict

from scipy.spatial import cKDTree


def main(path):
    # The deposited mmCIF also numbers the tRNA and SSU as separate entities.
    lsu_rnas = {"1", "2", "3", "4", "5", "6", "7", "85"}
    protein = "75"
    positions = defaultdict(list)
    names = defaultdict(list)
    columns = {}
    with gzip.open(path, "rt") as handle:
        for line in handle:
            if line.startswith("_atom_site."):
                columns[line.strip().split(".", 1)[1]] = len(columns)
            if not line.startswith(("ATOM ", "HETATM ")):
                continue
            fields = line.split()
            entity = fields[columns["label_entity_id"]]
            if entity != protein and entity not in lsu_rnas:
                continue
            if fields[columns["pdbx_PDB_model_num"]] != "1":
                continue
            if fields[columns["type_symbol"]] in {"H", "D"} or float(fields[columns["occupancy"]]) <= 0:
                continue
            xyz = tuple(float(fields[columns["Cartn_" + dim]]) for dim in "xyz")
            positions[entity].append(xyz)
            names[entity].append(tuple(fields[columns[k]] for k in (
                "auth_asym_id", "auth_comp_id", "auth_seq_id", "auth_atom_id"
            )))

    tree = cKDTree(positions[protein])
    for entity in sorted(lsu_rnas, key=int):
        distances, protein_indices = tree.query(positions[entity])
        closest = distances.argmin()
        if distances[closest] < 4:
            print(entity, f"{distances[closest]:.2f}", names[protein][protein_indices[closest]],
                  names[entity][closest])


if __name__ == "__main__":
    main(sys.argv[1])
