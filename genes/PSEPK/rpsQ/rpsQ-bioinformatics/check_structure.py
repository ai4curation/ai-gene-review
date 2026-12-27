"""Compare KT2440 uS17 to PAO1 uS17 and its 16S rRNA contact in PDB 7UNU."""
import argparse
import gzip
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="7UNU.cif.gz from the PDB")
    args = parser.parse_args()
    gene = Path(__file__).resolve().parents[1]
    target = SeqIO.read(gene / "rpsQ-uniprot.txt", "swiss")
    assert target.id == "Q88QM6"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    assert refs[entities["Q"]] == "Q9HWE4" and names[entities["Q"]] == "30S ribosomal protein S17"
    assert "16S" in names[entities["A"]]
    seqs = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    donor = "".join(seqs[entities["Q"]].split())
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identities = sum(target.seq[i] == donor[j] for j, i in pairs.items())
    print(f"KT2440 Q88QM6 and PAO1 Q9HWE4 share {identities} identical residues in {len(pairs)} aligned pairs "
          f"(lengths {len(target.seq)} and {len(donor)}).")

    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    atoms = {"Q": [], "A": []}
    for chain, pos, element, x, y, z in zip(*(data["_atom_site." + key] for key in fields)):
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((int(pos), (float(x), float(y), float(z))))
    distances, _ = cKDTree([p for _, p in atoms["A"]]).query([p for _, p in atoms["Q"]])
    sites = {pos - 1 for (pos, _), distance in zip(atoms["Q"], distances) if distance <= 5.0}
    conserved = sum(j in pairs and target.seq[pairs[j]] == donor[j] for j in sites)
    print(f"In the PAO1 initiation complex 7UNU, the closest modeled heavy atoms of uS17 "
          f"(chain Q) and 16S rRNA (chain A) are {min(distances):.1f} Å apart.")
    print(f"Of the {len(sites)} modeled PAO1 uS17 positions within 5 Å of 16S rRNA, {conserved} "
          f"align to identical residues in KT2440.")


if __name__ == "__main__":
    main()
