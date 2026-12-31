"""Report PAO1 uL11 sequence identity and its 23S RNA contacts in PDB 7UNR.

Usage: python check_ul11.py 7UNR.cif.gz
Coordinates: https://files.rcsb.org/download/7UNR.cif.gz
"""
import gzip
import sys
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from Bio.Align import PairwiseAligner, substitution_matrices
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


with gzip.open(sys.argv[1], "rt") as source:
    cif = MMCIF2Dict(source)
assert cif["_entry.id"] == ["7UNR"]
descriptions = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"], strict=True))
chain_entities = dict(zip(cif["_struct_asym.id"], cif["_struct_asym.entity_id"], strict=True))
assert descriptions["34"] == "50S ribosomal protein L11" and chain_entities["HA"] == "34"
assert descriptions["25"] == "23S Ribosomal RNA" and chain_entities["Y"] == "25"
polymers = dict(zip(cif["_entity_poly.entity_id"], cif["_entity_poly.pdbx_seq_one_letter_code_can"], strict=True))
donor = "".join(polymers["34"].split())
target_record = (Path(__file__).resolve().parents[1] / "rplK-uniprot.txt").read_text()
sequence_lines = target_record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1]
target = "".join(sequence_lines.split("//", 1)[0].split())
identical = sum(x == y for x, y in zip(target, donor, strict=True))
print(f"KT2440 uL11 (Q88QP5) and P. aeruginosa PAO1 uL11 (Q9HWC5, PDB 7UNR entity 34) "
      f"match at {identical} of {len(target)} positions in a full-length ungapped comparison.")

coords = np.array([cif["_atom_site.Cartn_" + axis] for axis in "xyz"], dtype=float).T
chains = np.array(cif["_atom_site.label_asym_id"])
heavy = ~np.isin(cif["_atom_site.type_symbol"], ["H", "D"])
protein = (chains == "HA") & heavy
rna = (chains == "Y") & heavy
sequence_ids = np.array(cif["_atom_site.label_seq_id"])[protein].astype(int)
distances, _ = cKDTree(coords[rna]).query(coords[protein])
contact_residues = set(sequence_ids[distances <= 4.0])
print(f"In P. aeruginosa PAO1 structure 7UNR, uL11 chain HA (author J) is modeled from "
      f"residue {min(sequence_ids)} to {max(sequence_ids)}. "
      f"{len(contact_residues)} uL11 residues have a heavy atom within 4 Å of "
      "23S rRNA chain Y (author A).")

# Compare the biochemically assayed species using the archived K-12 reference.

with urlopen("https://rest.uniprot.org/unisave/P0A7J7?format=txt&versions=180", timeout=30) as response:
    record = response.read().decode()
ecoli_lines = record.split("\nSQ   SEQUENCE", 1)[1].split("\n", 1)[1]
ecoli = "".join(ecoli_lines.split("//", 1)[0].split())
aligner = PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
alignment = aligner.align(target, ecoli)[0]
pairs = [(i, j) for i, j in alignment.indices.T if i >= 0 and j >= 0]
matching = sum(target[i] == ecoli[j] for i, j in pairs)
print(f"KT2440 uL11 and the E. coli K-12 reference (P0A7J7) share {matching} identities "
      f"across {len(pairs)} aligned residue pairs ({len(target)} and {len(ecoli)} residues in total).")
