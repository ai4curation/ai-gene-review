"""Read the uL15 reference tree and align protein sites to the release-19.0 reference row."""

from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR12934"
release = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
tree = release.tree(family)
alignment = release.alignment(family)
seq = {k.rsplit("UniProtKB=", 1)[-1]: v for k, v in release.sequences(family).items()}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
human = alignment[nodes["Q9P015"]]
anchor = embed_row(human, seq["Q9P015"])
sites = (59, 196)
cols = [column_of_position(anchor, pos) for pos in sites]
print(
    "Human Q9P015 sites",
    *(f"{pos}=column {col + 1}" for pos, col in zip(sites, cols)),
    sep="\t",
)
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

# Resolve the three gain nodes and the proposed green-plant pruning point in the release tree.
assessed = ("PTN000309575", "PTN000309578", "PTN000309650", "PTN000309644")
node_for_ptn = {ptn: node for node, ptn in tree.ptn_of.items()}
representatives = {
    "Q9P015",
    "P36520",
    "Q57U68",
    "P02413",
    "P25873",
    "Q9FLF3",
    "A0A067D6N7",
    "A0A067EDX3",
    "M4E6B6",
    "A0A078F2W6",
    "P73303",
    "Q7NEH0",
    "P22798",
    "A0A2K3CXF2",
    "A0A2K3D8F3",
}
for ptn in assessed:
    leaves = tree.leaves_below(node_for_ptn[ptn])
    members = {tree.leaf(leaf).accession for leaf in leaves}
    print(
        "clade", ptn, len(leaves), ",".join(sorted(members & representatives)), sep="\t"
    )
