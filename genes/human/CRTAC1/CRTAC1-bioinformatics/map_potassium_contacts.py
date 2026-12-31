"""Map deposited murine CRTAC1 potassium contacts to human CRTAC1-A.

Usage: python map_potassium_contacts.py /path/to/9etn.cif
Coordinates: https://www.ebi.ac.uk/pdbe/entry-files/download/9etn.cif
"""

import sys
from collections import defaultdict
from pathlib import Path

from Bio import Align, SeqIO
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def map_contacts(cif_path, human_record):
    cif = MMCIF2Dict(cif_path)
    assert cif["_entry.id"] == ["9ETN"]
    assert cif["_struct_ref.pdbx_db_accession"] == ["Q8R555"]
    mouse = "".join(cif["_entity_poly.pdbx_seq_one_letter_code_can"][0].split())
    human = str(SeqIO.read(human_record, "swiss").seq)
    aligner = Align.PairwiseAligner(mode="global", match_score=2, mismatch_score=-1,
                                    open_gap_score=-8, extend_gap_score=-1)
    alignment = aligner.align(mouse, human)[0]
    positions = {m + 1: h + 1 for m, h in alignment.indices.T if m >= 0 and h >= 0}
    fields = ("conn_type_id", "ptnr1_label_asym_id", "ptnr1_label_seq_id",
              "ptnr1_auth_seq_id", "ptnr1_label_atom_id", "ptnr2_label_comp_id",
              "ptnr2_auth_seq_id")
    groups = defaultdict(list)
    for kind, chain, seq, author, atom, ligand, ion in zip(
        *(cif["_struct_conn." + field] for field in fields), strict=True
    ):
        if kind == "metalc" and chain == "A" and ligand == "K":
            m = int(seq)
            h = positions[m]
            groups[ion].append(f"{mouse[m-1]}{author} {atom} / {human[h-1]}{h}")
    return groups


if __name__ == "__main__":
    record = Path(__file__).resolve().parents[1] / "CRTAC1-uniprot.txt"
    for ion, contacts in sorted(map_contacts(sys.argv[1], record).items()):
        print(f"9ETN potassium {ion} (mouse residue and atom / human residue): "
              + ", ".join(contacts) + ".")
