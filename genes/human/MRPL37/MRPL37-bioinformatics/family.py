"""Read the mL37 reference tree and align protein sites to the release-19.0 reference row."""

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR15889"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
seq = {k.rsplit("UniProtKB=", 1)[-1]: v for k, v in release.sequences(family).items()}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
human = alignment[nodes["Q9BZE1"]]
anchor = embed_row(human, seq["Q9BZE1"])
sites = (112, 173, 384)
cols = [column_of_position(anchor, pos) for pos in sites]
print(
    "Human Q9BZE1 sites",
    *(f"{pos}=column {col + 1}" for pos, col in zip(sites, cols)),
    sep="\t",
)
for accession, node in sorted(nodes.items()):
    row = alignment[node]
    paired = [(a, b) for a, b in zip(human, row) if a.isalpha() and b.isalpha()]
    print(
        accession,
        tree.leaf(node).organism,
        tree.subfamily_of[node],
        tree.ptn_of[node],
        f"identities {sum(a == b for a, b in paired)}/{len(paired)}",
        *(f"{pos}={row[col]}" for pos, col in zip(sites, cols)),
        sep="\t",
    )
