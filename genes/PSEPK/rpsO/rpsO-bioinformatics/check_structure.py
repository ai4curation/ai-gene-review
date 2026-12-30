"""Compare KT2440 uS15 with the PAO1 rRNA interfaces and E. coli assembly donor."""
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
    record = SeqIO.read(Path(__file__).with_name("P0ADZ4.fasta"), "fasta")
    assert record.id.split("|")[1] == "P0ADZ4"
    donor = str(record.seq)
    pairs, identical = align_positions(target, donor)
    print(f"KT2440 Q88DV9 and E. coli P0ADZ4 share {len(identical)} identities across "
          f"{len(pairs)} aligned residue pairs (lengths {len(target)} and {len(donor)}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="PDB 7UNU in gzip-compressed mmCIF format")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsO-uniprot.txt", "swiss")
    assert target.id == "Q88DV9"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entities["O"]] == "30S ribosomal protein S15" and accessions[entities["O"]] == "Q9HV58"
    partners = {"A": "16S Ribosomal RNA", "Y": "23S Ribosomal RNA"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    donor = "".join(sequences[entities["O"]].split())
    pairs, identical = align_positions(str(target.seq), donor)
    print(f"KT2440 Q88DV9 and PAO1 Q9HV58 share {len(identical)} identities across {len(pairs)} aligned "
          f"positions (lengths {len(target.seq)} and {len(donor)}).")
    atoms = {chain: [] for chain in ["O", *partners]}
    positions = []
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, pos, symbol, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and symbol not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
            if chain == "O":
                positions.append(int(pos) - 1)
    for chain, name in partners.items():
        distances, _ = cKDTree(atoms[chain]).query(atoms["O"])
        sites = {j for j, dist in zip(positions, distances) if dist <= 5.0}
        print(f"In 7UNU the closest modeled heavy atoms of PAO1 uS15 and {name} (chain {chain}) are "
              f"{min(distances):.1f} Å apart. Of {len(sites)} uS15 positions within 5 Å, "
              f"{len(sites & identical)} are identical in KT2440.")

    compare_ecoli(str(target.seq))


if __name__ == "__main__":
    main()
