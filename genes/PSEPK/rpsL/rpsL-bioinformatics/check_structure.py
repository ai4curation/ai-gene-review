"""Compare KT2440 uS12 to the same-genus 70S structure and identify its nearest rRNA atom."""
import argparse
import gzip
from pathlib import Path

from Bio import SeqIO
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cif", type=Path, help="7UNU.cif.gz from the Protein Data Bank")
args = parser.parse_args()
with gzip.open(args.cif, "rt") as stream:
    cif = MMCIF2Dict(stream)
assert cif["_entry.id"] == ["7UNU"]

def column(prefix, field):
    return cif[f"_{prefix}.{field}"]

descriptions = dict(zip(column("entity", "id"), column("entity", "pdbx_description")))
sequences = dict(zip(column("entity_poly", "entity_id"), column("entity_poly", "pdbx_seq_one_letter_code_can")))
entities = dict(zip(column("struct_asym", "id"), column("struct_asym", "entity_id")))
assert descriptions[entities["L"]] == "30S ribosomal protein S12"
assert descriptions[entities["A"]] == "16S Ribosomal RNA"
protein = sequences[entities["L"]].replace("\n", "")
gene = Path(__file__).resolve().parents[1] / "rpsL-uniprot.txt"
target = str(SeqIO.read(gene, "swiss").seq)
assert len(protein) == len(target)
identities = sum(a == b for a, b in zip(protein, target))
print(f"KT2440 Q88QP0 and 7UNU chain L match at {identities} of {len(target)} positions in an ungapped comparison.")

fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
atoms = {"A": [], "L": []}
for chain, residue, number, atom, element, x, y, z in zip(*(column("atom_site", field) for field in fields)):
    if chain in atoms and element not in {"H", "D"}:
        atoms[chain].append((f"{residue}{number} {atom}", (float(x), float(y), float(z))))
tree = cKDTree([point for name, point in atoms["A"]])
distances, partners = tree.query([point for name, point in atoms["L"]])
index = distances.argmin()
print(f"The closest modeled heavy atoms are uS12 {atoms['L'][index][0]} and 16S rRNA {atoms['A'][partners[index]][0]} ({distances[index]:.1f} Å).")
