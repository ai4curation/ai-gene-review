"""Print PANTHER 19.0 alignment columns for 1-based human SELENOO positions.

Run from the repository root with the PANTHER release database available.
With no arguments, reproduce PTHR12153-alignment.tsv. To select columns,
pass positions in the desired order, for example --positions 176 246 253.
"""
import argparse
from collections import Counter

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--positions", type=int, nargs="+", default=[338, 348, 176, 246, 253])
    positions = parser.parse_args().positions
    family = "PTHR12153"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.leaf(node).accession == "Q9BVL4")
    embedding = alignment.embedding(human)
    if embedding is None:
        parser.error("No alignment mapping for human Q9BVL4")

    columns = []
    headers = []
    for pos in positions:
        if pos < 1:
            parser.error("Use positive, 1-based Q9BVL4 positions")
        column = column_of_position(embedding, pos)
        if column is None or not embedding[column][1]:
            parser.error(f"Q9BVL4 position {pos} has no unambiguous alignment column")
        columns.append(column)
        headers.append(f"Q9BVL4_{alignment.rows[human][column]}{pos}_column")

    print("# PANTHER release", release.manifest()["release"], family)
    print("subfamily", "leaf", "member", *headers, sep="\t")
    for node in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.nodes[n].long_id)):
        residues = [alignment.rows[node][col] for col in columns]
        print(tree.subfamily_of[node], tree.ptn_of[node], tree.nodes[node].long_id, *residues, sep="\t")
    for subfamily, size in sorted(Counter(tree.subfamily_of[n] for n in leaves).items()):
        print(f"# {subfamily}: {size} leaves")


if __name__ == "__main__":
    main()
