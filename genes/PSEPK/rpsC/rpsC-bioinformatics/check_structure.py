"""Compare KT2440 uS3 with the uS3 and RNA chains in two deposited ribosome models."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def read_cif(path, expected):
    with gzip.open(path, "rt") as stream:
        data = MMCIF2Dict(stream)
    assert data["_entry.id"] == [expected]
    return data


def identity(target, donor):
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(target, donor)[0]
    pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
    return sum(target[i] == donor[j] for i, j in pairs), len(pairs)


def compare(data, target, entry, protein, donor, accession, partners, reference=None):
    entity = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entity[protein]] == "30S ribosomal protein S3" and refs[entity[protein]] == accession
    sequence = "".join(sequences[entity[protein]].split())
    if reference is not None:
        # The crystallographic construct may omit unresolved terminal residues.
        assert sequence in reference
        sequence = reference
    matches, pairs = identity(target, sequence)
    print(f"KT2440 uS3 and {donor} {accession} share {matches} identities across {pairs} aligned "
          f"residue pairs (lengths {len(target)} and {len(sequence)}).")
    fields = "label_asym_id label_comp_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    atoms = {chain: [] for chain in [protein, *partners]}
    for chain, res, pos, atom, element, x, y, z in zip(*(data["_atom_site." + f] for f in fields)):
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((f"{res}{pos} {atom}", (float(x), float(y), float(z))))
    for chain, rna in partners.items():
        assert names[entity[chain]] == rna
        distances, indices = cKDTree([xyz for _, xyz in atoms[chain]]).query([xyz for _, xyz in atoms[protein]])
        i = distances.argmin()
        print(f"In {entry} the nearest modeled heavy atoms of uS3 ({protein}) and {rna} ({chain}) "
              f"are {atoms[protein][i][0]} and {atoms[chain][indices[i]][0]}, {distances[i]:.1f} Å apart.")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("pao1", type=Path, help="7UNU.cif.gz")
parser.add_argument("ecoli", type=Path, help="6BY1.cif.gz")
parser.add_argument("reference", type=Path, help="E. coli K-12 P0A7V3 Swiss-Prot record")
args = parser.parse_args()
target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsC-uniprot.txt", "swiss")
ecoli = SeqIO.read(args.reference, "swiss")
assert target.id == "Q88QM9" and ecoli.id == "P0A7V3"
compare(read_cif(args.pao1, "7UNU"), str(target.seq), "7UNU", "C", "PAO1", "Q9HWE1",
        {"A": "16S Ribosomal RNA", "W": "mRNA"})
compare(read_cif(args.ecoli, "6BY1"), str(target.seq), "6BY1", "NA", "E. coli K-12", "P0A7V3",
        {"KA": "Messenger RNA"}, str(ecoli.seq))
