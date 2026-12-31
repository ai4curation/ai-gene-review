"""Compare native PAO1 uL16 RNA contacts and the sequences of the assayed orthologs."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def compare_sequences(target, other, accession):
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = [(i, j) for i, j in aligner.align(target, other)[0].indices.T if i >= 0 and j >= 0]
    identities = sum(target[i] == other[j] for i, j in pairs)
    print(f"KT2440 Q88QM8 and {accession} share {identities} identities across {len(pairs)} aligned "
          f"residue pairs (sequence lengths {len(target)} and {len(other)}).")


def compare_contacts(model):
    fields = ("label_asym_id", "label_atom_id", "type_symbol", "Cartn_x", "Cartn_y", "Cartn_z")
    chains = {"LA": [], "Y": [], "V": []}
    for chain, atom, element, x, y, z in zip(*(model["_atom_site." + key] for key in fields)):
        if chain in chains and element not in {"H", "D"}:
            chains[chain].append((float(x), float(y), float(z)))
    for chain, partner in (("Y", "23S rRNA"), ("V", "P-site initiator tRNA")):
        distances, _ = cKDTree(chains[chain]).query(chains["LA"])
        print(f"The closest modeled heavy atoms of PAO1 uL16 (LA) and {partner} ({chain}) "
              f"in 7UNU are {min(distances):.1f} Å apart.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("structure", type=Path, help="RCSB 7UNU.cif.gz")
    parser.add_argument("ecoli", type=Path, help="Swiss-Prot text for E. coli P0ADY7")
    args = parser.parse_args()
    kt = SeqIO.read(Path(__file__).resolve().parents[1] / "rplP-uniprot.txt", "swiss")
    ec = SeqIO.read(args.ecoli, "swiss")
    with gzip.open(args.structure, "rt") as handle:
        model = MMCIF2Dict(handle)
    assert kt.id == "Q88QM8" and ec.id == "P0ADY7" and model["_entry.id"] == ["7UNU"]
    entity = dict(zip(model["_struct_asym.id"], model["_struct_asym.entity_id"]))
    label = dict(zip(model["_entity.id"], model["_entity.pdbx_description"]))
    accession = dict(zip(model["_struct_ref.entity_id"], model["_struct_ref.pdbx_db_accession"]))
    seq = dict(zip(model["_entity_poly.entity_id"], model["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert accession[entity["LA"]] == "Q9HWE2" and label[entity["LA"]] == "50S ribosomal protein L16"
    assert label[entity["V"]] == "P-site initiator tRNA" and label[entity["Y"]] == "23S Ribosomal RNA"
    compare_sequences(str(kt.seq), "".join(seq[entity["LA"]].split()), "PAO1 Q9HWE2")
    compare_sequences(str(kt.seq), str(ec.seq), "E. coli K-12 P0ADY7")
    compare_contacts(model)


if __name__ == "__main__":
    main()
