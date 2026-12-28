"""Compare KT2440 bS6 with the PAO1 rRNA interfaces and E. coli bS6."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def align_positions(target, donor):
    """Return zero-based donor-to-target pairs and identical donor positions."""
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(target, donor)[0].indices.T if min(i, j) >= 0}
    identical = {j for j, i in pairs.items() if target[i] == donor[j]}
    return pairs, identical


def compare_ecoli(target):
    record = SeqIO.read(Path(__file__).with_name("P02358.fasta"), "fasta")
    assert record.id == "P02358"
    # UniProt P02358 displays the fully modified chain. Its encoded chain is 1–131.
    assert len(record.seq) == 135 and str(record.seq[131:]) == "EEEE"
    donor = str(record.seq[:131])
    pairs, identical = align_positions(target, donor)
    print(f"KT2440 Q88DE8 and the encoded E. coli P02358 chain share {len(identical)} identities across "
          f"{len(pairs)} aligned residue pairs (lengths {len(target)} and {len(donor)}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="PDB 7UNU in gzip-compressed mmCIF format")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsF-uniprot.txt", "swiss")
    assert target.id == "Q88DE8"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entities["F"]] == "30S ribosomal protein S6" and accessions[entities["F"]] == "Q9HUM9"
    partners = {"A": "16S Ribosomal RNA", "R": "30S ribosomal protein S18"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    donor = "".join(sequences[entities["F"]].split())
    pairs, identical = align_positions(str(target.seq), donor)
    print(f"KT2440 Q88DE8 and PAO1 Q9HUM9 share {len(identical)} identities across {len(pairs)} aligned "
          f"positions (lengths {len(target.seq)} and {len(donor)}).")
    atoms = {chain: [] for chain in ["F", *partners]}
    positions = []
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, pos, symbol, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and symbol not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
            if chain == "F":
                positions.append(int(pos) - 1)
    for chain, name in partners.items():
        distances, _ = cKDTree(atoms[chain]).query(atoms["F"])
        sites = {j for j, dist in zip(positions, distances) if dist <= 5.0}
        print(f"In 7UNU the closest modeled heavy atoms of PAO1 bS6 and {name} (chain {chain}) are "
              f"{min(distances):.1f} Å apart. Of {len(sites)} bS6 positions within 5 Å, "
              f"{len(sites & identical)} are identical in KT2440.")

    compare_ecoli(str(target.seq))


if __name__ == "__main__":
    main()
