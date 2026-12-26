"""Replay the 8A0N native-chain comparison from the two deposited records."""

import json
from pathlib import Path

from Bio import SwissProt

folder = Path(__file__).resolve().parent
entity = json.loads((folder / "8A0N-entity1.json").read_text())
with (folder.parent / "DFR1-uniprot.txt").open() as handle:
    protein = SwissProt.read(handle)

construct = "".join(entity["entity_poly"]["pdbx_seq_one_letter_code_can"].split())
native = construct[9:]
pairs = zip(native, protein.sequence, strict=True)
identities = sum(left == right for left, right in pairs)
print(entity["rcsb_id"], entity["reference_sequence_identifiers"][0]["database_accession"])
print(f"{len(construct)} deposited residues, {len(native)} compared with {protein.accessions[0]}")
print(f"{identities} identities across {len(native)} aligned residues")
