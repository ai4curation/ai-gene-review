"""Read the bL12 reference tree and align protein sites to the release-19.0 reference row."""

from collections import Counter, defaultdict
from functools import reduce

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR45987"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
seq = {k.rsplit("UniProtKB=", 1)[-1]: v for k, v in release.sequences(family).items()}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
human = alignment[nodes["P52815"]]
anchor = embed_row(human, seq["P52815"])
sites = (48, 157, 181)
cols = [column_of_position(anchor, pos) for pos in sites]
print(
    "Human P52815 sites",
    *(f"{pos}=column {col + 1}" for pos, col in zip(sites, cols)),
    sep="\t",
)
node_by_ptn = {p: n for n, p in tree.ptn_of.items()}
plant_pair = set(tree.leaves_below(node_by_ptn["PTN005269405"]))
print("PTN005269405", "descendant leaves", len(plant_pair), sep="\t")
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
        "inside PTN005269405" if node in plant_pair else "outside PTN005269405",
        f"identities {sum(a == b for a, b in paired)}/{len(paired)}",
        *(
            f"{pos}={'gap' if row[col] == '-' else row[col]}"
            for pos, col in zip(sites, cols)
        ),
        sep="\t",
    )

for pos, col in zip(sites, cols):
    counts = Counter(alignment[leaf][col] for leaf in nodes.values())
    print(
        "alignment composition",
        "human position " + str(pos),
        "column " + str(col + 1),
        " ".join(
            f"{letter if letter != '-' else 'gap'}={count}"
            for letter, count in sorted(counts.items())
        ),
        sep="\t",
    )
