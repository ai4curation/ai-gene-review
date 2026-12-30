"""Measure conservation of three experimentally annotated KANSL1 PEHE residues."""
import csv
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR22443"
POSITIONS = {910: "E", 917: "F", 921: "H"}


def measurements():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = release.alignment(FAMILY)
    anchor = next(an for family, an in release.locate_accession("Q7Z3B3") if family == FAMILY)
    sequence = release.sequences(FAMILY)[tree.nodes[anchor].long_id]
    embedding = embed_row(alignment[anchor], sequence)
    columns = []
    for pos, residue in POSITIONS.items():
        column = column_of_position(embedding, pos)
        if column is None or alignment[anchor][column] != residue:
            raise ValueError(f"Cannot locate {residue}{pos} unambiguously")
        columns.append(column)
    leaves = sorted(tree.leaves_below(tree.root))
    duplication = tree.an_of["PTN000500246"]
    for node in (tree.root, duplication, *tree.nodes[duplication].children):
        counts = Counter(tree.subfamily_of[leaf] for leaf in tree.leaves_below(node))
        yield "clade", tree.ptn_of[node], ", ".join(f"{sf}={n}" for sf, n in sorted(counts.items()))
    for sf in sorted({tree.subfamily_of[leaf] for leaf in leaves}):
        group = [leaf for leaf in leaves if tree.subfamily_of[leaf] == sf]
        counts = []
        for (pos, expected), col in zip(POSITIONS.items(), columns, strict=True):
            chars = Counter(alignment[leaf][col] for leaf in group)
            counts.append(f"{expected}{pos} col {col + 1}: " + ", ".join(f"{aa}={n}" for aa, n in sorted(chars.items())))
        yield "subfamily alignment", sf, " | ".join(counts)
    for leaf in leaves:
        identity = tree.leaf(leaf)
        residues = "".join(alignment[leaf][col] for col in columns)
        if residues == "---":
            residues = "no aligned residues."
        yield "leaf", identity.accession, f"{identity.organism} | {identity.db}={identity.gene_id} | {tree.ptn_of[leaf]} | {tree.subfamily_of[leaf]} | {residues}"


if __name__ == "__main__":
    with Path(__file__).with_name("family.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("type", "identifier", "observation"))
        writer.writerows(measurements())
