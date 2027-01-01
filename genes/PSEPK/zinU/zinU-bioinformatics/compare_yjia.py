"""Compare KT2440 ZinU with the two experimentally studied YjiA proteins.

Pass a directory containing P24203.txt (UniSave release 171), A0A0H3NQ07.txt
(release 45), and the deposited 4IXM.cif. The KT2440 record is gene-local.
"""

import sys
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def read_record(path):
    with path.open() as stream:
        return SwissProt.read(stream)


data = Path(sys.argv[1])
target = read_record(Path(__file__).resolve().parents[1] / "zinU-uniprot.txt")
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"))
aligner.open_gap_score = -10
aligner.extend_gap_score = -0.5

for accession in ["P24203", "A0A0H3NQ07"]:
    donor = read_record(data / f"{accession}.txt")
    alignment = aligner.align(donor.sequence, target.sequence)[0]
    positions = {int(a) + 1: int(b) + 1 for a, b in alignment.indices.T if a >= 0 and b >= 0}
    identities = sum(donor.sequence[a - 1] == target.sequence[b - 1] for a, b in positions.items())
    print(f"{accession} ({len(donor.sequence)} aa) and Q88E29 ({len(target.sequence)} aa): "
          f"{identities}/{len(positions)} paired residues identical.")
    for start, end in [(11, 19), (37, 37), (42, 42), (64, 67)]:
        left, right = positions[start], positions[end]
        print(f"{accession} {start}-{end} {donor.sequence[start-1:end]} -> "
              f"Q88E29 {left}-{right} {target.sequence[left-1:right]}")

cif = MMCIF2Dict(str(data / "4IXM.cif"))
print(cif["_struct.title"][0], cif["_struct_ref.pdbx_db_accession"][0])
print("Expression host:", cif["_entity_src_gen.pdbx_host_org_scientific_name"][0],
      cif["_entity_src_gen.pdbx_host_org_strain"][0])
fields = ["ptnr1_auth_asym_id", "ptnr1_auth_comp_id", "ptnr1_auth_seq_id",
          "ptnr1_label_atom_id", "ptnr2_auth_asym_id", "ptnr2_auth_comp_id",
          "ptnr2_auth_seq_id", "pdbx_dist_value"]
for chain, residue, position, atom, Zn_chain, ligand, number, distance in zip(
    *(cif[f"_struct_conn.{field}"] for field in fields), strict=True
):
    if chain == Zn_chain == "A" and ligand == "ZN" and number == "401":
        print(f"4IXM A/{residue}{position}/{atom} to A/ZN401: {distance} angstrom")
