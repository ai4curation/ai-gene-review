"""Report alignment characters at specified positions of a PANTHER anchor protein."""
import argparse
import csv
import sys
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("family")
    parser.add_argument("anchor", help="UniProt accession")
    parser.add_argument("positions", type=int, nargs="+", help="one-based sequence positions")
    args = parser.parse_args()

    release = PantherRelease(args.database)
    tree = release.tree(args.family)
    if tree is None:
        parser.error(f"No tree for {args.family}")
    alignment = release.alignment(args.family)
    anchor = tree.find_leaf(f"UniProtKB:{args.anchor}")
    if anchor is None or anchor not in alignment:
        parser.error(f"No aligned leaf for {args.anchor}")
    sequence = release.sequences(args.family)[tree.nodes[anchor].long_id]
    embedding = embed_row(alignment[anchor], sequence)
    if embedding is None:
        parser.error("The aligned anchor does not match its full-length sequence")

    columns = []
    headers = []
    for position in args.positions:
        column = column_of_position(embedding, position)
        if position < 1 or column is None or not embedding[column][1]:
            parser.error(f"Position {position} has no unique alignment column")
        columns.append(column)
        headers.append(f"{sequence[position - 1]}{position}_col{column + 1}")

    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["subfamily", "organism", "accession", "gene_id", *headers])
    leaves = (node for node in tree.nodes if tree.is_leaf(node))
    for node in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.leaf(n).accession)):
        leaf = tree.leaf(node)
        if node not in alignment:
            parser.error(f"Tree leaf {leaf.accession} is missing from the alignment")
        residues = [alignment[node][column] for column in columns]
        writer.writerow([tree.subfamily_of[node], leaf.organism, leaf.accession,
                         f"{leaf.db}:{leaf.gene_id}", *residues])


if __name__ == "__main__":
    main()
