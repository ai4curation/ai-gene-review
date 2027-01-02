"""Print the PANTHER 19.0 family column homologous to canonical human HSDL1 F218.

From the repository root, after just fetch-panther-release, run
uv run python interpro/panther/PTHR44889/hsdl1_residues.py
and redirect stdout to PTHR44889-F218.tsv beside this script.
"""
import csv
import sys
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    family = "PTHR44889"
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"Missing tree for {family}")
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    human = tree.an_of["PTN002552703"]
    coordinates = alignment.embedding(human)
    if not coordinates or coordinates.count((218, True)) != 1:
        raise ValueError("Cannot place human residue 218 unambiguously")
    column = coordinates.index((218, True))
    if alignment.rows[human][column] != "F":
        raise ValueError("Expected human F218")

    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(["leaf", "sequence_id", "alignment_column", "residue_at_human_F218"])
    for leaf, row in sorted(alignment.rows.items(), key=lambda item: tree.ptn_of[item[0]]):
        writer.writerow([tree.ptn_of[leaf], tree.nodes[leaf].long_id, column + 1, row[column]])


if __name__ == "__main__":
    main()
