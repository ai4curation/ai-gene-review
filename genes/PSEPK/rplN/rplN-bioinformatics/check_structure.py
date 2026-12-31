"""Compare KT2440 uL14 to PAO1 uL14 and its ribosomal RNA contacts in PDB 7UNU."""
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
    target = SeqIO.read(gene / "rplN-uniprot.txt", "swiss")
    assert target.id == "Q88QM5"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    assert refs[entities["JA"]] == "Q9HWE5" and names[entities["JA"]] == "50S ribosomal protein L14"
    partners = {"A": "16S Ribosomal RNA", "Y": "23S Ribosomal RNA"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    seqs = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    donor = "".join(seqs[entities["JA"]].split())
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identities = sum(target.seq[i] == donor[j] for j, i in pairs.items())
    print(f"KT2440 Q88QM5 and PAO1 Q9HWE5 share {identities} identical residues in {len(pairs)} aligned pairs "
          f"(lengths {len(target.seq)} and {len(donor)}).")

    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    atoms = {chain: [] for chain in ["JA", *partners]}
    for chain, pos, element, x, y, z in zip(*(data["_atom_site." + key] for key in fields)):
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append((int(pos), (float(x), float(y), float(z))))
    for chain, name in partners.items():
        distances, _ = cKDTree([p for _, p in atoms[chain]]).query([p for _, p in atoms["JA"]])
        sites = {pos - 1 for (pos, _), distance in zip(atoms["JA"], distances) if distance <= 5.0}
        conserved = sum(j in pairs and target.seq[pairs[j]] == donor[j] for j in sites)
        print(f"In 7UNU, PAO1 uL14 (chain JA) is {min(distances):.1f} Å from {name} "
              f"(chain {chain}) at the closest modeled heavy atoms. Of the {len(sites)} "
              f"uL14 positions within 5 Å, {conserved} are identical in KT2440.")



if __name__ == "__main__":
    main()
