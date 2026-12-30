"""Count PTHR21024 model residues aligned to human ETFRF1 positions 14–16."""

from collections import Counter
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main() -> None:
    family = "PTHR21024"
    release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
    if release.manifest()["release"] != "19.0":
        raise ValueError("This analysis requires PANTHER 19.0.")
    tree = release.tree(family)
    if tree is None:
        raise ValueError(f"No tree for {family}")
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    human = tree.find_leaf("UniProtKB:Q6IPR1")
    if human is None:
        raise ValueError("The human anchor is missing.")
    embedding = alignment.embedding(human)
    if embedding is None:
        raise ValueError("Cannot map the human row to the full sequence.")
    columns = [embedding.index((position, True)) for position in range(14, 17)]

    def motif(leaf: str) -> str:
        return "".join(alignment.rows[leaf][column] for column in columns)

    print("One-based model columns:", *(column + 1 for column in columns))
    for accession in ("Q6IPR1", "Q9VJG4"):
        leaf = tree.find_leaf(f"UniProtKB:{accession}")
        if leaf is None:
            raise ValueError(f"Missing reference leaf {accession}")
        print(accession, leaf, motif(leaf))

    print("Clade\tLeaves\tMotifs (count)")
    for node in (tree.root, *tree.nodes[tree.root].children):
        leaves = tree.leaves_below(node)
        counts = Counter(motif(leaf) for leaf in leaves)
        counts_text = ", ".join(f"{key} ({count})" for key, count in counts.most_common())
        print(f"{tree.nodes[node].taxon}\t{len(leaves)}\t{counts_text}")


if __name__ == "__main__":
    main()
