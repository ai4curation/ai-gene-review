"""Print both windows of the PTHR38648 alignment table from PANTHER release 19.0."""

from pathlib import Path

from Bio import SwissProt

from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    release = PantherRelease()
    tree = release.tree("PTHR38648")
    alignment = release.alignment("PTHR38648")
    if tree is None or not alignment:
        raise ValueError("Missing PTHR38648 in the local PANTHER release")
    leaves = tree.leaves_below(tree.root)
    human_leaf = next(node for node in leaves if tree.leaf(node).accession == "Q96LL3")
    human_row = alignment[human_leaf]
    reference_columns = [col for col, residue in enumerate(human_row) if residue.isalpha()]
    with Path("genes/human/FIMP1/FIMP1-uniprot.txt").open() as record:
        sequence = SwissProt.read(record).sequence
    if "".join(human_row[col] for col in reference_columns) != sequence:
        raise ValueError("Human alignment row differs from the displayed Q96LL3 sequence")
    if sequence.count("FFDY") != 1:
        raise ValueError("Expected one FFDY motif in Q96LL3")
    motif_start = sequence.index("FFDY")
    motif_columns = reference_columns[motif_start : motif_start + 4]
    membrane_columns = reference_columns[99:120]  # UniProt TRANSMEM 100..120 (inclusive)
    print("Species | UniProt | PANTHER leaf | FFDY window | Residues aligned to Q96LL3 100–120")
    for node in leaves:
        leaf = tree.leaf(node)
        motif = "".join(alignment[node][col] for col in motif_columns)
        membrane = "".join(alignment[node][col] for col in membrane_columns)
        print(f"{leaf.organism} | {leaf.accession} | {tree.ptn_of[node]} | {motif} | {membrane}")


if __name__ == "__main__":
    main()
