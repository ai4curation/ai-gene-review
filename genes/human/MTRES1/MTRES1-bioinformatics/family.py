"""Summarize the release 19.0 tree and RNA-surface alignment of PTHR13633."""
import argparse
from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def summarize(database):
    release = PantherRelease(database)
    family = "PTHR13633"
    tree = release.tree(family)
    human = next(n for n in tree.leaves_below(tree.root) if tree.leaf(n).accession == "Q9P0P8")
    node = next(n for n, ptn in tree.ptn_of.items() if ptn == "PTN000341770")
    alignment = release.alignment(family)
    canonical = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q9P0P8"))
    embedded = embed_row(alignment[human], canonical)
    for label, ancestor in [("Family", tree.root), ("Bilateria", node)]:
        leaves = tree.leaves_below(ancestor)
        species = {tree.leaf(leaf).organism for leaf in leaves}
        print(f"{label}: {len(leaves)} sequences from {len(species)} species.")
    leaves = tree.leaves_below(node)
    for position in (143, 145, 149, 156, 158):
        column = column_of_position(embedded, position)
        if column is None or alignment[human][column] != canonical[position - 1]:
            raise ValueError(f"Cannot map Q9P0P8 residue {position}")
        counts = Counter(alignment[leaf][column] for leaf in leaves)
        residue = canonical[position - 1]
        print(f"Q9P0P8 {residue}{position}: {counts[residue]}/{len(leaves)} identical at alignment column {column + 1}.")
    for family_id in ("PTHR13633", "PTHR11831"):
        other = release.tree(family_id)
        for leaf in other.leaves_below(other.root):
            if other.leaf(leaf).accession == "P71020":
                print(f"P71020: {family_id}, leaf {leaf}.")
        for ancestor, ptn in other.ptn_of.items():
            if ptn == "PTN000216478":
                print(f"{ptn}: {family_id}, node {ancestor}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="path to PANTHER19.0.sqlite")
    summarize(parser.parse_args().database)
