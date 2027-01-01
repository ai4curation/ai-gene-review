"""Report all PANTHER leaves at the model column containing an anchor residue."""

import argparse
from collections import Counter

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family")
    parser.add_argument("accession", help="UniProt accession of the anchor leaf")
    parser.add_argument("position", type=int, help="One-based position in the full protein")
    args = parser.parse_args()

    release = PantherRelease()
    tree = release.tree(args.family)
    if tree is None:
        parser.error(f"Unknown PANTHER family {args.family}")
    leaves = tree.leaves_below(tree.root)
    anchors = [node for node in leaves if tree.leaf(node).accession == args.accession]
    if len(anchors) != 1 or args.position < 1:
        parser.error("Specify a unique leaf accession and a positive sequence position")

    alignment = FamilyAlignment(tree, release.alignment(args.family), release.sequences(args.family))
    columns = alignment.embedding(anchors[0]) or []
    matches = [i for i, anchor in enumerate(columns) if anchor == (args.position, True)]
    if len(matches) != 1:
        parser.error("Anchor position does not map unambiguously to one model column")
    column = matches[0]
    residues = {node: alignment.rows[node][column] for node in leaves}
    counts = Counter(residues.values())

    print(f"# {args.family} alignment column {column + 1}")
    print()
    print(f"PANTHER release {release.manifest()['release']}, UniProtKB:{args.accession}, "
          f"residue {args.position}, one-based model column {column + 1}.")
    print()
    for residue, count in sorted(counts.items()):
        print(f"Column {column + 1} contains {residue} in {count} of {len(leaves)} leaves.")
    print()
    print("| Organism code | UniProt accession | PAINT leaf | Residue |")
    print("|---|---|---|---|")
    for node in leaves:
        leaf = tree.leaf(node)
        print(f"| {leaf.organism} | {leaf.accession} | {tree.ptn_of[node]} | {residues[node]} |")


if __name__ == "__main__":
    main()
