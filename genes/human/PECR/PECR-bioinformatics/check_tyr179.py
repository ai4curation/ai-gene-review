"""Report the human Tyr179 match column in PANTHER release 19.0 full leaf sequences.

Run from the repository root with the release installed:
    uv run python genes/human/PECR/PECR-bioinformatics/check_tyr179.py
"""
from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    release = PantherRelease()
    family = "PTHR24317"
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    _, ancestor = release.locate_node("PTN001213257")
    _, human = next(hit for hit in release.locate_accession("Q9BY49") if hit[0] == family)
    anchor = alignment.embedding(human)
    assert alignment.sequence(human)[178:183] == "YNLTK"
    columns = [column_of_position(anchor, position) for position in range(179, 184)]
    assert all(column is not None for column in columns)
    print("organism\taccession\tposition\tnative_segment")
    for leaf in tree.leaves_below(ancestor):
        entry = tree.leaf(leaf)
        mapping = alignment.embedding(leaf)
        positions = [mapping[column] for column in columns] if mapping else []
        contiguous = positions and all(certain and pos == positions[0][0] + offset
                                       for offset, (pos, certain) in enumerate(positions))
        if not contiguous or positions[0][0] < 1:
            print(entry.organism, entry.accession, "-", "unscorable", sep="\t")
            continue
        start = positions[0][0]
        segment = alignment.sequence(leaf)[start - 1:start + 4]
        assert segment == "".join(alignment.rows[leaf][column] for column in columns)
        print(entry.organism, entry.accession, start, segment, sep="\t")


if __name__ == "__main__":
    main()
