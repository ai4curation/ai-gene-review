"""Measure ribosomal RNA and zinc contacts of PAO1 bL31 in PDB 7UNU."""
import argparse
import gzip
from pathlib import Path
from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mmcif", type=Path, help="7UNU.cif.gz")
    parser.add_argument("target", type=Path, help="KT2440 Q88CU3 UniProt flat file")
    args = parser.parse_args()
    target = SeqIO.read(args.target, "swiss")
    assert target.id == "Q88CU3"
    with gzip.open(args.mmcif, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    refs = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    seqs = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    protein = entities["ZA"]
    assert refs[protein] == "Q9HUD0" and names[protein] == "50S ribosomal protein L31"
    donor = "".join(seqs[protein].split())
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    pairs = {j: i for i, j in aligner.align(str(target.seq), donor)[0].indices.T if min(i, j) >= 0}
    identical = {j for j, i in pairs.items() if target.seq[i] == donor[j]}
    print(f"KT2440 Q88CU3 and PAO1 Q9HUD0 share {len(identical)} identities across {len(pairs)} aligned residue pairs.")
    ecoli = SeqIO.read(Path(__file__).with_name("P0A7M9.fasta"), "fasta")
    assert ecoli.id == "P0A7M9"
    indices = aligner.align(target.seq, ecoli.seq)[0].indices.T
    paired = [(i, j) for i, j in indices if min(i, j) >= 0]
    conserved = sum(target.seq[i] == ecoli.seq[j] for i, j in paired)
    cysteines = [f"{j+1}/{i+1}" for i, j in paired if target.seq[i] == ecoli.seq[j] == "C"]
    print(f"E. coli P0A7M9 and KT2440 Q88CU3 share {conserved} identities across {len(paired)} aligned residue pairs; conserved cysteines (E. coli/KT2440) are {', '.join(cysteines)}.")
    partners = {"A": "16S Ribosomal RNA", "Y": "23S Ribosomal RNA", "Z": "5S Ribosomal RNA"}
    for chain, label in partners.items():
        assert names[entities[chain]] == label
    atoms = {chain: [] for chain in ["ZA", *partners]}
    zinc = []
    sites = []
    fields = "label_asym_id label_seq_id label_atom_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, seq_id, atom, element, x, y, z in zip(*(data["_atom_site." + key] for key in fields)):
        xyz = tuple(map(float, (x, y, z)))
        if element.upper() == "ZN":
            zinc.append(xyz)
        if chain in atoms and element not in {"H", "D"}:
            atoms[chain].append(xyz)
            if chain == "ZA":
                sites.append((int(seq_id)-1, atom))
    for chain, label in partners.items():
        dist, _ = cKDTree(atoms[chain]).query(atoms["ZA"])
        near = {j for (j, _), value in zip(sites, dist) if value <= 5}
        print(f"PAO1 bL31 lies {min(dist):.1f} Å from {label} (chain {chain}); {len(near)} bL31 positions are within 5 Å and {len(near & identical)} are identical in KT2440.")
    dist, ion = cKDTree(zinc).query(atoms["ZA"])
    ligands = [(j, atom, value, idx) for (j, atom), value, idx in zip(sites, dist, ion) if value < 3]
    assert ligands and len({idx for _, _, _, idx in ligands}) == 1
    for j, atom, value, _ in ligands:
        i = pairs[j]
        print(f"PAO1 bL31 {donor[j]}{j+1} {atom} is {value:.2f} Å from the modeled zinc and aligns to KT2440 {target.seq[i]}{i+1}.")


if __name__ == "__main__":
    main()
