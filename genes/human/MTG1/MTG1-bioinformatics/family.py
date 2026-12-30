"""Map MTG1 nucleotide-contact residues and the DGP3 leaf in the PANTHER 19.0 tree."""
import argparse
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def summarize(database):
    release = PantherRelease(database)
    family = "PTHR45782"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    leaf_for = {tree.leaf(leaf).accession: leaf for leaf in leaves}
    human = leaf_for["Q9BT17"]
    align = release.alignment(family)
    seq = next(s for key, s in release.sequences(family).items() if key.endswith("UniProtKB=Q9BT17"))
    embedded = embed_row(align[human], seq)
    for pos in (86, 156, 157):
        column = column_of_position(embedded, pos)
        residue = seq[pos - 1]
        if column is None or align[human][column] != residue:
            raise ValueError(f"Cannot map Q9BT17 residue {pos}")
        same = sum(align[leaf][column] == residue for leaf in leaves)
        print(f"Q9BT17 {residue}{pos}: {same}/{len(leaves)} identical at alignment column {column + 1}.")
    plant = leaf_for["Q8H1F6"]
    ancestors = {tree.ptn_of[n] for n in tree.lineage(plant)}
    for node in ("PTN000119720", "PTN000872791"):
        relationship = "inside" if node in ancestors else "outside"
        print(f"Q8H1F6 {tree.ptn_of[plant]} is {relationship} the subtree at {node}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="path to PANTHER19.0.sqlite")
    summarize(parser.parse_args().database)
