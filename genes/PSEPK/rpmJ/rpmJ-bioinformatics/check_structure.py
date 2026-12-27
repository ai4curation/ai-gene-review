"""Map 23S RNA contacts and the metal-binding residues of PAO1 bL36 with the KT2440 protein."""
import argparse
import gzip
from math import dist
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="PDB 7UNU in gzip-compressed mmCIF format")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpmJ-uniprot.txt", "swiss")
    assert target.id == "P61113"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entities["EB"]] == "50S ribosomal protein L36" and accessions[entities["EB"]] == "Q9HWF6"
    partners = {"Y": "23S Ribosomal RNA"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    donor = "".join(sequences[entities["EB"]].split())
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identical = {j for j, i in pairs.items() if target.seq[i] == donor[j]}
    print(f"KT2440 P61113 and PAO1 Q9HWF6 share {len(identical)} identities across {len(pairs)} aligned "
          f"positions (lengths {len(target.seq)} and {len(donor)}).")
    atoms = {chain: [] for chain in ["EB", *partners]}
    positions = []
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, pos, symbol, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and symbol not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
            if chain == "EB":
                positions.append(int(pos) - 1)
    target_ligands = sorted(int(feature.location.start) for feature in target.features
                            if feature.type == "BINDING" and feature.qualifiers.get("ligand") == "Zn(2+)")
    donor_indices = {i: j for j, i in pairs.items()}
    ligands = [donor_indices[i] for i in target_ligands]
    assert all(j in identical for j in ligands)
    assert "".join(donor[j] for j in ligands) == "CCCH"
    residue_names = {"C": "Cys", "H": "His"}
    sites = [f"{residue_names[target.seq[i]]}{i + 1}" for i in target_ligands]
    print(f"The PAO1 and KT2440 sequences conserve the candidate ligands {', '.join(sites[:-1])} and {sites[-1]}.")
    zinc = []
    for symbol, x, y, z in zip(*(data["_atom_site." + field] for field in
                                  ("type_symbol", "Cartn_x", "Cartn_y", "Cartn_z"))):
        if symbol.upper() == "ZN":
            zinc.append((float(x), float(y), float(z)))
    if zinc:
        zinc_distances, indices = cKDTree(zinc).query(atoms["EB"])
        nearest = zinc[indices[zinc_distances.argmin()]]
        ligand_atoms = {"CYS": "SG", "HIS": "ND1"}
        target_atoms = {}
        atom_fields = "label_asym_id label_comp_id label_atom_id label_seq_id Cartn_x Cartn_y Cartn_z".split()
        for chain, comp, atom, pos, x, y, z in zip(*(data["_atom_site." + f] for f in atom_fields)):
            if chain == "EB" and ligand_atoms.get(comp) == atom and int(pos) - 1 in ligands:
                target_atoms[int(pos)] = (float(x), float(y), float(z))
        assert set(target_atoms) == {j + 1 for j in ligands}
        for pos in sorted(target_atoms):
            print(f"PAO1 bL36 {donor[pos - 1]}{pos} ligand atom to the same modeled Zn: {dist(target_atoms[pos], nearest):.1f} Å.")
        print(f"The nearest modeled zinc ion is {min(zinc_distances):.1f} Å from a PAO1 bL36 heavy atom.")
    else:
        print("PDB 7UNU contains no modeled zinc atom.")
    for chain, name in partners.items():
        distances, _ = cKDTree(atoms[chain]).query(atoms["EB"])
        sites = {j for j, dist in zip(positions, distances) if dist <= 5.0}
        print(f"In 7UNU the closest modeled heavy atoms of PAO1 bL36 and {name} (chain {chain}) are "
              f"{min(distances):.1f} Å apart. Of {len(sites)} bL36 positions within 5 Å, "
              f"{len(sites & identical)} are identical in KT2440.")


if __name__ == "__main__":
    main()
