"""Compare KT2440 uL4 with the assayed E. coli protein and the PAO1 70S particle."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def identity(target, donor):
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target, donor)[0]
    pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    return sum(target[i] == donor[j] for i, j in pairs), len(pairs)


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cif", type=Path, help="7UNU.cif.gz from the PDB")
parser.add_argument("ecoli", type=Path, help="Swiss-Prot P60723 (sequence version 1)")
args = parser.parse_args()
with gzip.open(args.cif, "rt") as stream:
    data = MMCIF2Dict(stream)
assert data["_entry.id"] == ["7UNU"]
entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
assert names[entities["CA"]] == "50S ribosomal protein L4" and accessions[entities["CA"]] == "Q9HWD6"
assert names[entities["Y"]] == "23S Ribosomal RNA"

gene = Path(__file__).resolve().parents[1] / "rplD-uniprot.txt"
target = SeqIO.read(gene, "swiss")
ecoli = SeqIO.read(args.ecoli, "swiss")
assert target.id == "Q88QN4" and ecoli.id == "P60723"
for name, seq in [("PAO1 Q9HWD6 (7UNU chain CA)", sequences[entities["CA"]].replace("\n", "")),
                  ("E. coli K-12 P60723", str(ecoli.seq))]:
    matches, pairs = identity(str(target.seq), seq)
    print(f"KT2440 uL4 and {name} share {matches} identities over {pairs} aligned residue pairs "
          f"(sequence lengths {len(target.seq)} and {len(seq)}).")

fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
atoms = {"CA": [], "Y": []}
for chain, residue, position, atom, element, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
    if chain in atoms and element not in {"H", "D"}:
        atoms[chain].append((f"{residue}{position} {atom}", (float(x), float(y), float(z))))
rna = atoms["Y"]
protein = atoms["CA"]
distances, partners = cKDTree([point for _, point in rna]).query([point for _, point in protein])
i = distances.argmin()
print(f"In the PAO1 model, the closest uL4 and 23S rRNA heavy atoms are {protein[i][0]} "
      f"(chain CA) and {rna[partners[i]][0]} (chain Y), {distances[i]:.1f} Å apart.")
