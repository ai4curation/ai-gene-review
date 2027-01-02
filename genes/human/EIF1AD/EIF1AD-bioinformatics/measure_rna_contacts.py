"""Report heavy-atom proximity between EIF1AD and 18S RNA in human PDB 6ZXG."""
import argparse
import gzip

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import numpy as np
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cif_gz", help="6ZXG model in gzipped PDBx/mmCIF format")
    args = parser.parse_args()
    with gzip.open(args.cif_gz, "rt") as handle:
        model = MMCIF2Dict(handle)
    if model["_entry.id"][0].upper() != "6ZXG":
        parser.error("Expected the deposited model 6ZXG")
    fields = ["auth_asym_id", "label_entity_id", "type_symbol", "auth_seq_id",
              "Cartn_x", "Cartn_y", "Cartn_z"]
    atoms = zip(*(model["_atom_site." + field] for field in fields), strict=True)
    coordinates = {"j": [], "2": []}
    residues = {"j": [], "2": []}
    for chain, entity, element, residue, x, y, z in atoms:
        if (chain, entity) in {("j", "35"), ("2", "1")} and element not in {"D", "H"}:
            coordinates[chain].append((float(x), float(y), float(z)))
            residues[chain].append(int(residue))
    proteins = np.asarray(coordinates["j"])
    neighbors = cKDTree(coordinates["2"]).query_ball_point(proteins, 4.0)
    pairs = {(residues["j"][i], residues["2"][j])
             for i, indices in enumerate(neighbors) for j in indices}
    print(f"In 6ZXG, {len(set(p for p, _ in pairs))} modeled EIF1AD residues lie within "
          f"4 Å of {len(set(r for _, r in pairs))} different 18S rRNA nucleotides.")
    print("EIF1AD residue and 18S nucleotide, author numbering")
    for protein, rna in sorted(pairs):
        print(protein, rna, sep="\t")


if __name__ == "__main__":
    main()
