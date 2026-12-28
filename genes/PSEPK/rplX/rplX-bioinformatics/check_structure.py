"""Compare KT2440 uL24 to PAO1 uL24 and its ribosomal RNA contacts in PDB 7UNU."""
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
    target = SeqIO.read(gene / "rplX-uniprot.txt", "swiss")
    assert target.id == "Q88QM4"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    assert refs[entities["TA"]] == "Q9HWE6" and names[entities["TA"]] == "50S ribosomal protein L24"
    assert names[entities["Y"]] == "23S Ribosomal RNA"
    seqs = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    donor = "".join(seqs[entities["TA"]].split())
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identities = sum(target.seq[i] == donor[j] for j, i in pairs.items())
    print(f"KT2440 Q88QM4 and PAO1 Q9HWE6 share {identities} identical residues in {len(pairs)} aligned pairs "
          f"(lengths {len(target.seq)} and {len(donor)}).")

    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    atoms = {"TA": [], "Y": []}
    for chain, pos, element, x, y, z in zip(*(data["_atom_site." + key] for key in fields)):
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((int(pos), (float(x), float(y), float(z))))
    distances, _ = cKDTree([p for _, p in atoms["Y"]]).query([p for _, p in atoms["TA"]])
    sites = {pos - 1 for (pos, _), distance in zip(atoms["TA"], distances) if distance <= 5.0}
    conserved = sum(j in pairs and target.seq[pairs[j]] == donor[j] for j in sites)
    print(f"In 7UNU, PAO1 uL24 (chain TA) is {min(distances):.1f} Å from 23S rRNA "
          f"(chain Y) at the closest modeled heavy atoms. Of the {len(sites)} "
          f"uL24 positions within 5 Å, {conserved} are identical in KT2440.")


if __name__ == "__main__":
    main()
