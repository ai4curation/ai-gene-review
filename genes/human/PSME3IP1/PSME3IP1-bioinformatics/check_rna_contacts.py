"""Report nearest modeled heavy atoms between FAM192A and RNA in 7W59 or 7W5A.

Run with the deposited wwPDB .cif.gz file(s) as arguments. These two coordinate
files use the author chain identifiers X (protein), H (U2) and G (intron).
"""
import gzip
import sys
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def report(path):
    with gzip.open(path, "rt") as handle:
        model = MMCIF2Dict(handle)
    fields = ("group_PDB", "type_symbol", "auth_asym_id", "auth_seq_id",
              "auth_atom_id", "Cartn_x", "Cartn_y", "Cartn_z")
    chains = {chain: [] for chain in ("X", "H", "G")}
    for group, element, chain, residue, atom, x, y, z in zip(
            *(model["_atom_site." + field] for field in fields), strict=True):
        if group == "ATOM" and element != "H" and chain in chains:
            chains[chain].append((residue, atom, (float(x), float(y), float(z))))
    protein = chains["X"]
    for chain in ("H", "G"):
        rna = chains[chain]
        tree = cKDTree([atom[2] for atom in rna])
        distances, indices = tree.query([atom[2] for atom in protein])
        i = distances.argmin()
        j = indices[i]
        print(f"{path.name.split('.')[0].upper()} | X {protein[i][0]} {protein[i][1]}"
              f" | {chain} {rna[j][0]} {rna[j][1]} | {distances[i]:.2f} Å")
        neighbors = tree.query_ball_point([atom[2] for atom in protein], r=4.0)
        protein_residues = sorted({int(atom[0]) for atom, hits in zip(protein, neighbors) if hits})
        rna_residues = sorted({int(rna[j][0]) for hits in neighbors for j in hits})
        pairs = sum(len(hits) for hits in neighbors)
        print(f"{path.name.split('.')[0].upper()} | X–{chain} | {pairs} heavy-atom pairs within 4.0 Å"
              f" | protein residues {protein_residues} | RNA residues {rna_residues}")


if __name__ == "__main__":
    for filename in sys.argv[1:]:
        report(Path(filename))
