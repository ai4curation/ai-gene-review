"""Compare KT2440 uS7 to the same-genus 70S structure and identify its nearest rRNA atom."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cif", type=Path, help="7UNU.cif.gz from the Protein Data Bank")
parser.add_argument("ecoli", type=Path, help="UniProt P02359 entry version 244 in Swiss-Prot format")
args = parser.parse_args()
with gzip.open(args.cif, "rt") as stream:
    cif = MMCIF2Dict(stream)
assert cif["_entry.id"] == ["7UNU"]

def column(prefix, field):
    return cif[f"_{prefix}.{field}"]

descriptions = dict(zip(column("entity", "id"), column("entity", "pdbx_description")))
sequences = dict(zip(column("entity_poly", "entity_id"), column("entity_poly", "pdbx_seq_one_letter_code_can")))
entities = dict(zip(column("struct_asym", "id"), column("struct_asym", "entity_id")))
assert descriptions[entities["G"]] == "30S ribosomal protein S7"
assert descriptions[entities["A"]] == "16S Ribosomal RNA"
protein = sequences[entities["G"]].replace("\n", "")
gene = Path(__file__).resolve().parents[1] / "rpsG-uniprot.txt"
target = str(SeqIO.read(gene, "swiss").seq)
assert len(protein) == len(target)
identities = sum(a == b for a, b in zip(protein, target))
print(f"KT2440 Q88QN9 and 7UNU chain G match at {identities} of {len(target)} positions in an ungapped comparison.")

fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
atoms = {"A": [], "G": []}
for chain, residue, number, atom, element, x, y, z in zip(*(column("atom_site", field) for field in fields)):
    if chain in atoms and element not in {"H", "D"}:
        atoms[chain].append((f"{residue}{number} {atom}", (float(x), float(y), float(z))))
tree = cKDTree([point for name, point in atoms["A"]])
distances, partners = tree.query([point for name, point in atoms["G"]])
index = distances.argmin()
print(f"The closest modeled heavy atoms are uS7 {atoms['G'][index][0]} and 16S rRNA {atoms['A'][partners[index]][0]} ({distances[index]:.1f} Å).")

reference = SeqIO.read(args.ecoli, "swiss")
assert reference.id == "P02359"
aligner = Align.PairwiseAligner(mode="global")
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5
alignment = aligner.align(target, reference.seq)[0]
pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
matches = sum(target[i] == reference.seq[j] for i, j in pairs)
print(f"KT2440 uS7 and E. coli K-12 P02359 share {matches} identities in {len(pairs)} aligned residue pairs.")
print(alignment.format())
