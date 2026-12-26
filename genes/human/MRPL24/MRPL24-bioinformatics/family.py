"""Read the uL24m reference tree and align protein sites to the release-19.0 reference row."""

from collections import defaultdict
from functools import reduce

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR12903"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
seq = {k.rsplit("UniProtKB=", 1)[-1]: v for k, v in release.sequences(family).items()}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
human = alignment[nodes["Q96A35"]]
anchor = embed_row(human, seq["Q96A35"])
sites = (91, 94, 111, 137)
cols = [column_of_position(anchor, pos) for pos in sites]
print(
    "Human Q96A35 sites",
    *(f"{pos}=column {col + 1}" for pos, col in zip(sites, cols)),
    sep="\t",
)
node_by_ptn = {p: n for n, p in tree.ptn_of.items()}
plastid = set(tree.leaves_below(node_by_ptn["PTN008543930"]))
print("PTN008543930", "descendant leaves", len(plastid), sep="\t")
groups = defaultdict(list)
for leaf in nodes.values():
    groups[tree.subfamily_of[leaf]].append(leaf)
for subfamily, leaves in sorted(groups.items()):
    ancestor = reduce(tree.mrca, leaves)
    print(
        "subfamily MRCA",
        subfamily,
        tree.ptn_of[ancestor],
        "subfamily leaves",
        len(leaves),
        "MRCA leaves",
        len(tree.leaves_below(ancestor)),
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
        "inside PTN008543930" if node in plastid else "outside PTN008543930",
        f"identities {sum(a == b for a, b in paired)}/{len(paired)}",
        *(
            f"{pos}={'gap' if row[col] == '-' else row[col]}"
            for pos, col in zip(sites, cols)
        ),
        sep="\t",
    )
