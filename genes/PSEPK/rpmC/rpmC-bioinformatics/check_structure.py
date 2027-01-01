"""Compare KT2440 uL29 with its orthologs and RNA or protein neighbors in 7UNU and 5GAF."""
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
    return {j: i for i, j in aligner.align(target, donor)[0].indices.T if i >= 0 and j >= 0}


def report_identity(target, donor, accession):
    paired = align(target, donor)
    matches = sum(target[i] == donor[j] for j, i in paired.items())
    print(f"KT2440 Q88QM7 and {accession} share {matches} identities across {len(paired)} aligned "
          f"residue pairs (sequence lengths {len(target)} and {len(donor)}).")


def measure(path, entry, chain, partners, target, reference=None):
    with gzip.open(path, "rt") as stream:
        data = MMCIF2Dict(stream)
    assert data["_entry.id"] == [entry]
    entity = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    seqs = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entity[chain]] == "50S ribosomal protein L29"
    sequence = "".join(seqs[entity[chain]].split())
    if reference is None:
        refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
        assert refs[entity[chain]] == "Q9HWE3"
        report_identity(target, sequence, "PAO1 Q9HWE3")
    else:
        assert sequence in reference
        report_identity(target, reference, "E. coli K-12 P0A7M6")
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    atoms = {key: [] for key in [chain, *partners]}
    for key, pos, element, x, y, z in zip(*(data["_atom_site." + f] for f in fields)):
        if key in atoms and element not in {"H", "D"}:
            atoms[key].append((int(pos), (float(x), float(y), float(z))))
    for key, label in partners.items():
        assert names[entity[key]] == label
        distances, _ = cKDTree([xyz for _, xyz in atoms[key]]).query([xyz for _, xyz in atoms[chain]])
        print(f"In {entry}, the closest modeled heavy atoms of uL29 ({chain}) and {label} ({key}) "
              f"are {min(distances):.1f} Å apart.")
        if reference is not None:
            sites = sorted({pos - 1 for (pos, _), dist in zip(atoms[chain], distances) if dist <= 5.0})
            assert sites
            paired = align(target, reference)
            donor_sites = [pos + reference.index(sequence) for pos in sites]
            same = sum(pos in paired and reference[pos] == target[paired[pos]] for pos in donor_sites)
            print(f"Of {len(sites)} modeled uL29 residue positions within 5.0 Å of Ffh in 5GAF, "
                  f"{same} align to identical residues in KT2440.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pao1", type=Path, help="7UNU.cif.gz")
    parser.add_argument("ecoli", type=Path, help="5GAF.cif.gz")
    parser.add_argument("reference", type=Path, help="Swiss-Prot P0A7M6 text")
    args = parser.parse_args()
    kt = SeqIO.read(Path(__file__).resolve().parents[1] / "rpmC-uniprot.txt", "swiss")
    ec = SeqIO.read(args.reference, "swiss")
    assert kt.id == "Q88QM7" and ec.id == "P0A7M6"
    measure(args.pao1, "7UNU", "XA", {"Y": "23S Ribosomal RNA", "SA": "50S ribosomal protein L23"}, str(kt.seq))
    measure(args.ecoli, "5GAF", "BA", {"IA": "Signal recognition particle protein"}, str(kt.seq), str(ec.seq))


if __name__ == "__main__":
    main()
