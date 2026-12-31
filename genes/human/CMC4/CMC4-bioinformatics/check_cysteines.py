"""Compare the four human twin-Cx9C cysteines in the PANTHER 19.0 family alignment."""

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    family = "PTHR15590"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    leaves = tree.leaves_below(tree.root)
    human = next(node for node in leaves if tree.nodes[node].long_id.endswith("=P56277"))
    positions = (7, 17, 28, 38)
    embedding = alignment.embedding(human)
    columns = [column_of_position(embedding, pos) for pos in positions]
    assert all(column is not None and embedding[column][1] for column in columns)
    assert all(alignment.rows[human][column] == "C" for column in columns)

    print("PANTHER tip\tReference protein\tResidues aligned to human C7/C17/C28/C38")
    for node in leaves:
        residues = "".join(alignment.rows[node][column] for column in columns)
        print(f"{tree.ptn_of[node]}\t{tree.nodes[node].long_id}\t{residues}")


if __name__ == "__main__":
    main()
