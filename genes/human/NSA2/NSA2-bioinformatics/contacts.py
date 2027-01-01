# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython==1.85", "scipy==1.16.1"]
# ///
"""Count modeled interchain contacts at a heavy-atom distance cutoff."""
import argparse
import gzip
from pathlib import Path

from Bio.PDB import MMCIFParser
from scipy.spatial import cKDTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("coordinates", type=Path, help="gzipped PDB mmCIF file")
parser.add_argument("protein_chain", help="author chain ID")
parser.add_argument("rna_chains", nargs="+", help="author chain IDs")
parser.add_argument("--cutoff", type=float, default=4.0, help="distance in angstroms")
args = parser.parse_args()
if args.cutoff <= 0 or args.protein_chain in args.rna_chains:
    parser.error("Use distinct protein and RNA chains and a positive cutoff.")
with gzip.open(args.coordinates, "rt") as handle:
    model = MMCIFParser(QUIET=True).get_structure("complex", handle)[0]

def heavy_atoms(chain):
    return [atom for atom in model[chain].get_atoms()
            if atom.element not in {"H", "D"} and atom.get_occupancy() != 0]

protein = heavy_atoms(args.protein_chain)
print("protein_chain\trna_chain\tcutoff_A\tprotein_residues\trna_residues\tmin_distance_A")
for chain in args.rna_chains:
    rna = heavy_atoms(chain)
    tree = cKDTree([atom.coord for atom in rna])
    coordinates = [atom.coord for atom in protein]
    distances, _ = tree.query(coordinates)
    neighbors = tree.query_ball_point(coordinates, args.cutoff)
    protein_residues = {atom.parent.id for atom, hits in zip(protein, neighbors) if hits}
    nucleotides = {rna[i].parent.id for hits in neighbors for i in hits}
    print(f"{args.protein_chain}\t{chain}\t{args.cutoff:g}\t{len(protein_residues)}\t"
          f"{len(nucleotides)}\t{min(distances):.2f}")
