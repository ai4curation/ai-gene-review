"""Compare KT2440 uS19 with the assayed E. coli protein and the PAO1 70S particle."""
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


def heavy_atoms(data, chains):
    atoms = {chain: [] for chain in chains}
    fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, residue, position, atom, element, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((f"{residue}{position} {atom}", (float(x), float(y), float(z))))
    return atoms


def nearest_pair(protein, partner):
    distances, partners = cKDTree([point for _, point in partner]).query([point for _, point in protein])
    index = distances.argmin()
    return protein[index][0], partner[partners[index]][0], distances[index]


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cif", type=Path, help="7UNU.cif.gz from the PDB")
parser.add_argument("ecoli", type=Path, help="Swiss-Prot P0A7U3 (sequence version 2)")
parser.add_argument("elongation", type=Path, help="E. coli 7K00.cif.gz from the PDB")
args = parser.parse_args()
with gzip.open(args.cif, "rt") as stream:
    data = MMCIF2Dict(stream)
assert data["_entry.id"] == ["7UNU"]
entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
assert names[entities["S"]] == "30S ribosomal protein S19" and accessions[entities["S"]] == "Q9HWD9"
assert names[entities["Y"]] == "23S Ribosomal RNA"

gene = Path(__file__).resolve().parents[1] / "rpsS-uniprot.txt"
target = SeqIO.read(gene, "swiss")
ecoli = SeqIO.read(args.ecoli, "swiss")
assert target.id == "Q88QN1" and ecoli.id == "P0A7U3"
for name, seq in [("PAO1 Q9HWD9 (7UNU chain S)", sequences[entities["S"]].replace("\n", "")),
                  ("E. coli K-12 P0A7U3", str(ecoli.seq))]:
    matches, pairs = identity(str(target.seq), seq)
    print(f"KT2440 uS19 and {name} share {matches} identities over {pairs} aligned residue pairs "
          f"(sequence lengths {len(target.seq)} and {len(seq)}).")

assert names[entities["A"]].lower() == "16s ribosomal rna"
assert names[entities["M"]] == "30S ribosomal protein S13"
atoms = heavy_atoms(data, ["S", "A", "Y", "M"])
for chain, label in [("A", "16S rRNA"), ("M", "uS13"), ("Y", "23S rRNA")]:
    protein_atom, partner_atom, distance = nearest_pair(atoms["S"], atoms[chain])
    print(f"In the PAO1 model, the closest uS19 and {label} heavy atoms are {protein_atom} "
          f"(chain S) and {partner_atom} (chain {chain}), {distance:.1f} Å apart.")

# The 7K00 particle contains A-site tRNA, which is absent from 7UNU.
with gzip.open(args.elongation, "rt") as stream:
    elongation = MMCIF2Dict(stream)
assert elongation["_entry.id"] == ["7K00"]
names = dict(zip(elongation["_entity.id"], elongation["_entity.pdbx_description"]))
chains = dict(zip(elongation["_struct_asym.id"], elongation["_struct_asym.entity_id"]))


def chain_for(name):
    matches = [chain for chain, entity in chains.items() if names[entity] == name]
    assert len(matches) == 1
    return matches[0]


small = chain_for("30S ribosomal protein S19")
trna = chain_for("A-site tRNA-val")
atoms = heavy_atoms(elongation, [small, trna])
protein_atom, partner_atom, distance = nearest_pair(atoms[small], atoms[trna])
print(f"In the unrotated E. coli 7K00 particle, the closest modeled uS19 and A-site tRNA heavy atoms are "
      f"{protein_atom} (chain {small}) and {partner_atom} (chain {trna}), {distance:.1f} Å apart.")
