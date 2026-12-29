"""Map ribosomal RNA and L20 contacts of PAO1 bL21 with the KT2440 protein."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="PDB 7UNU in gzip-compressed mmCIF format")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rplU-uniprot.txt", "swiss")
    assert target.id == "Q88Q10"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entities["QA"]] == "50S ribosomal protein L21" and accessions[entities["QA"]] == "Q9HVL6"
    partners = {"Y": "23S Ribosomal RNA", "Z": "5S Ribosomal RNA", "PA": "50S ribosomal protein L20"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    donor = "".join(sequences[entities["QA"]].split())
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identical = {j for j, i in pairs.items() if target.seq[i] == donor[j]}
    print(f"KT2440 Q88Q10 and PAO1 Q9HVL6 share {len(identical)} identities across {len(pairs)} aligned "
          f"positions (lengths {len(target.seq)} and {len(donor)}).")
    atoms = {chain: [] for chain in ["QA", *partners]}
    positions = []
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, pos, symbol, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and symbol not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
            if chain == "QA":
                positions.append(int(pos) - 1)
    for chain, name in partners.items():
        distances, _ = cKDTree(atoms[chain]).query(atoms["QA"])
        sites = {j for j, dist in zip(positions, distances) if dist <= 5.0}
        print(f"In 7UNU the closest modeled heavy atoms of PAO1 bL21 and {name} (chain {chain}) are "
              f"{min(distances):.1f} Å apart. Of {len(sites)} bL21 positions within 5 Å, "
              f"{len(sites & identical)} are identical in KT2440.")


if __name__ == "__main__":
    main()
