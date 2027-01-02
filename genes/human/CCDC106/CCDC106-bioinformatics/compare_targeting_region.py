"""Compare the human CCDC106 regulatory serines and NLS in the PANTHER 19.0 alignment."""

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    family = "PTHR16477"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    tips = tree.leaves_below(tree.root)
    human = next(node for node in tips if tree.nodes[node].long_id.endswith("=Q9BWC9"))
    embedding = alignment.embedding(human)
    positions = [130, 147, *range(151, 165)]
    columns = [column_of_position(embedding, position) for position in positions]
    assert all(column is not None and embedding[column][1] for column in columns)
    assert "".join(alignment.rows[human][column] for column in columns) == "SSRRRQKQKGGASRRR"

    print("Tip\tMember\tSubfamily\tS130\tS147\tHuman NLS columns 151-164")
    for node in tips:
        residues = [alignment.rows[node][column] for column in columns]
        print("\t".join([tree.ptn_of[node], tree.nodes[node].long_id,
                         tree.subfamily_of[node], *residues[:2], "".join(residues[2:])]))


if __name__ == "__main__":
    main()
