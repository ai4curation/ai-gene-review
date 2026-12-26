"""Compare KT2440 uL23 with the assayed E. coli protein and the PAO1 70S particle."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def align(target, donor):
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target, donor)[0]
    pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    return pairs


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("cif", type=Path, help="7UNU.cif.gz from the PDB")
parser.add_argument("ecoli", type=Path, help="Swiss-Prot P0ADZ0 (sequence version 1)")
parser.add_argument("srp_cif", type=Path, help="5GAF.cif.gz, the E. coli RNC–SRP complex")
args = parser.parse_args()
with gzip.open(args.cif, "rt") as stream:
    data = MMCIF2Dict(stream)
assert data["_entry.id"] == ["7UNU"]
entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
assert names[entities["SA"]] == "50S ribosomal protein L23" and accessions[entities["SA"]] == "Q9HWD7"
assert names[entities["Y"]] == "23S Ribosomal RNA"

gene = Path(__file__).resolve().parents[1] / "rplW-uniprot.txt"
target = SeqIO.read(gene, "swiss")
ecoli = SeqIO.read(args.ecoli, "swiss")
assert target.id == "Q88QN3" and ecoli.id == "P0ADZ0"
for name, seq in [("PAO1 Q9HWD7 (7UNU chain SA)", sequences[entities["SA"]].replace("\n", "")),
                  ("E. coli K-12 P0ADZ0", str(ecoli.seq))]:
    aligned = align(str(target.seq), seq)
    pairs = len(aligned)
    matches = sum(target.seq[i] == seq[j] for i, j in aligned)
    print(f"KT2440 uL23 and {name} share {matches} identities over {pairs} aligned residue pairs "
          f"(sequence lengths {len(target.seq)} and {len(seq)}).")

fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
atoms = {"SA": [], "Y": []}
for chain, residue, position, atom, element, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
    if chain in atoms and element not in {"H", "D"}:
        atoms[chain].append((f"{residue}{position} {atom}", (float(x), float(y), float(z))))
rna = atoms["Y"]
protein = atoms["SA"]
distances, partners = cKDTree([point for _, point in rna]).query([point for _, point in protein])
i = distances.argmin()
print(f"In the PAO1 model, the closest uL23 and 23S rRNA heavy atoms are {protein[i][0]} "
      f"(chain SA) and {rna[partners[i]][0]} (chain Y), {distances[i]:.1f} Å apart.")

ec_to_kt = {j: i for i, j in align(str(target.seq), str(ecoli.seq))}
i = ec_to_kt[17]
assert ecoli.seq[17] == "E"
print(f"E. coli uL23 Glu18 aligns to {target.seq[i]}{i + 1} in KT2440 Q88QN3.")

with gzip.open(args.srp_cif, "rt") as stream:
    srp = MMCIF2Dict(stream)
assert srp["_entry.id"] == ["5GAF"]
entities = dict(zip(srp["_struct_asym.id"], srp["_struct_asym.entity_id"]))
names = dict(zip(srp["_entity.id"], srp["_entity.pdbx_description"]))
assert names[entities["W"]] == "50S ribosomal protein L23"
assert names[entities["IA"]] == "Signal recognition particle protein"
sequences = dict(zip(srp["_entity_poly.entity_id"], srp["_entity_poly.pdbx_seq_one_letter_code_can"]))
model_seq = sequences[entities["W"]].replace("\n", "")
model_to_ec = {j: i for i, j in align(str(ecoli.seq), model_seq)}
atoms = {"W": [], "IA": []}
for chain, residue, position, atom, element, x, y, z in zip(*(srp["_atom_site." + field] for field in fields)):
    if chain in atoms and element not in {"H", "D"}:
        atoms[chain].append((int(position), (float(x), float(y), float(z))))
tree = cKDTree([xyz for _, xyz in atoms["IA"]])
distances, _ = tree.query([xyz for _, xyz in atoms["W"]])
sites = sorted({pos for (pos, _), distance in zip(atoms["W"], distances) if distance <= 5.0})
assert sites
print("5GAF uL23 sites within 5.0 Å of modeled Ffh heavy atoms (E. coli reference → KT2440):")
for pos in sites:
    ec = model_to_ec[pos - 1]
    kt = ec_to_kt.get(ec)
    mapped = "gap" if kt is None else f"{target.seq[kt]}{kt + 1}"
    print(f"{ecoli.seq[ec]}{ec + 1} → {mapped}")
