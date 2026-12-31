"""Compare KT2440 uS2 with the PAO1 rRNA interface and E. coli bS1 docking elements."""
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
    record = SeqIO.read(Path(__file__).with_name("P0A7V0.fasta"), "fasta")
    assert record.id.split("|")[1] == "P0A7V0"
    donor = str(record.seq)
    pairs, identical = align_positions(target, donor)
    print(f"KT2440 Q88MI0 and E. coli P0A7V0 share {len(identical)} identities across "
          f"{len(pairs)} aligned residue pairs (lengths {len(target)} and {len(donor)}).")

    # PMID:22412910, Figure 6: one-based, inclusive E. coli S2α2 boundaries.
    hairpin = range(109, 150)
    mapped = [pairs[j] for j in hairpin if j in pairs]
    if not mapped:
        raise ValueError("No KT2440 residues align to the E. coli S2α2 hairpin")
    matches = sum(j in identical for j in hairpin)
    print(f"Of {len(hairpin)} E. coli S2α2 residues (P0A7V0 110–150), {len(mapped)} align "
          f"to Q88MI0 residues {mapped[0] + 1}–{mapped[-1] + 1} and {matches} are identical.")

    # Globular-domain S1 contacts identified in PMID:25510494, Figure 2.
    contacts = []
    for residue, position in [("F", 32), ("D", 188), ("D", 205), ("R", 208)]:
        j = position - 1
        assert donor[j] == residue
        target_site = f"{target[pairs[j]]}{pairs[j] + 1}" if j in pairs else "gap"
        contacts.append(f"{residue}{position} to {target_site}")
    print("E. coli uS2 globular-domain contacts map to KT2440 as follows: "
          + ", ".join(contacts) + ".")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", type=Path, help="PDB 7UNU in gzip-compressed mmCIF format")
    args = parser.parse_args()
    target = SeqIO.read(Path(__file__).resolve().parents[1] / "rpsB-uniprot.txt", "swiss")
    assert target.id == "Q88MI0"
    with gzip.open(args.coordinates, "rt") as handle:
        data = MMCIF2Dict(handle)
    assert data["_entry.id"] == ["7UNU"]
    entities = dict(zip(data["_struct_asym.id"], data["_struct_asym.entity_id"]))
    names = dict(zip(data["_entity.id"], data["_entity.pdbx_description"]))
    accessions = dict(zip(data["_struct_ref.entity_id"], data["_struct_ref.pdbx_db_accession"]))
    sequences = dict(zip(data["_entity_poly.entity_id"], data["_entity_poly.pdbx_seq_one_letter_code_can"]))
    assert names[entities["B"]] == "30S ribosomal protein S2" and accessions[entities["B"]] == "O82850"
    partners = {"A": "16S Ribosomal RNA"}
    for chain, name in partners.items():
        assert names[entities[chain]] == name
    donor = "".join(sequences[entities["B"]].split())
    pairs, identical = align_positions(str(target.seq), donor)
    print(f"KT2440 Q88MI0 and PAO1 O82850 share {len(identical)} identities across {len(pairs)} aligned "
          f"positions (lengths {len(target.seq)} and {len(donor)}).")
    atoms = {chain: [] for chain in ["B", *partners]}
    positions = []
    fields = "label_asym_id label_seq_id type_symbol Cartn_x Cartn_y Cartn_z".split()
    for chain, pos, symbol, x, y, z in zip(*(data["_atom_site." + field] for field in fields)):
        if chain in atoms and symbol not in {"H", "D"}:
            atoms[chain].append((float(x), float(y), float(z)))
            if chain == "B":
                positions.append(int(pos) - 1)
    for chain, name in partners.items():
        distances, _ = cKDTree(atoms[chain]).query(atoms["B"])
        sites = {j for j, dist in zip(positions, distances) if dist <= 5.0}
        print(f"In 7UNU the closest modeled heavy atoms of PAO1 uS2 and {name} (chain {chain}) are "
              f"{min(distances):.1f} Å apart. Of {len(sites)} uS2 positions within 5 Å, "
              f"{len(sites & identical)} are identical in KT2440.")

    compare_ecoli(str(target.seq))


if __name__ == "__main__":
    main()
