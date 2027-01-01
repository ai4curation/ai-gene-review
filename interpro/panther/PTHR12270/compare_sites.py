"""Compare the two human LARGE1 DXD sites across the PANTHER 19 family alignment."""
import csv
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    release = PantherRelease()
    family = "PTHR12270"
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    anchor = tree.find_leaf("UniProtKB:O95461")
    positions = (242, 243, 244, 563, 564, 565)
    mapping = alignment.embedding(anchor)
    columns = [column_of_position(mapping, pos) for pos in positions]
    assert all(col is not None and mapping[col][1] for col in columns)
    sequence = alignment.sequence(anchor)
    assert all(sequence[pos - 1] == "D" for pos in (242, 244, 563, 565))

    path = Path(__file__).with_name("catalytic-sites.tsv")
    with path.open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(("accession", "organism", "subfamily", "leaf", "root_daughter",
                         "xyl_site", "glca_site", "xyl_positions", "glca_positions"))
        for leaf in sorted(tree.leaves_below(tree.root), key=lambda an: tree.nodes[an].long_id):
            entry = tree.leaf(leaf)
            root_daughter = next(ch for ch in tree.nodes[tree.root].children
                                 if tree.is_ancestor(ch, leaf))
            row = alignment.rows[leaf]
            mapped = alignment.embedding(leaf)
            residues = [row[col].upper() for col in columns]
            numbers = [str(mapped[col][0]) if mapped and mapped[col][1] and row[col] != "-"
                       else "." for col in columns]
            writer.writerow((entry.accession, entry.organism, tree.subfamily_of[leaf],
                             tree.ptn_of[leaf], tree.ptn_of[root_daughter],
                             "".join(residues[:3]), "".join(residues[3:]),
                             ",".join(numbers[:3]), ",".join(numbers[3:])))


if __name__ == "__main__":
    main()
