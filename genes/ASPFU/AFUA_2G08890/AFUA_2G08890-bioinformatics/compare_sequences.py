"""Reproduce the Q4X1T0–6DRS comparison from the deposited records."""

import json
from pathlib import Path

from Bio import SwissProt
from Bio.Align import PairwiseAligner, substitution_matrices


def main() -> None:
    here = Path(__file__).resolve().parent
    with (here.parent / "AFUA_2G08890-uniprot.txt").open() as handle:
        target = SwissProt.read(handle)
    polymer = json.loads((here / "6DRS_polymer_1.json").read_text())
    ligand = json.loads((here / "6DRS_nonpolymer_4.json").read_text())
    entry = json.loads((here / "6DRS_polymer_ids.json").read_text())

    sequence = polymer["entity_poly"]["pdbx_seq_one_letter_code_can"]
    aligner = PairwiseAligner(
        mode="global",
        substitution_matrix=substitution_matrices.load("BLOSUM62"),
        open_gap_score=-10,
        extend_gap_score=-0.5,
    )
    alignment = aligner.align(target.sequence, sequence)[0]
    counts = alignment.counts()
    pairs = counts.identities + counts.mismatches

    print(f"{target.accessions[0]}: {len(target.sequence)} residues")
    print(f"{polymer['rcsb_id']}: {len(sequence)} residues")
    print(f"Source: {polymer['rcsb_entity_source_organism'][0]['ncbi_scientific_name']}")
    print(f"Protein: {polymer['rcsb_polymer_entity']['pdbx_description']}")
    print(f"{entry['rcsb_id']} polymer entity IDs: {', '.join(entry['polymer_entity_ids'])}")
    print(f"{ligand['rcsb_id']}: {ligand['pdbx_entity_nonpoly']['comp_id']} "
          f"({ligand['rcsb_nonpolymer_entity']['pdbx_description']})")
    print(f"Aligned residue pairs: {pairs}")
    print(f"Identities: {counts.identities} ({counts.identities / pairs:.1%} of pairs)")
    print(f"Substitutions: {counts.mismatches}")
    print(f"Gap positions: {counts.gaps}")


if __name__ == "__main__":
    main()
