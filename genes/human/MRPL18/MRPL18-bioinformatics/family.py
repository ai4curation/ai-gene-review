"""Map human uL18m residues and branch assignments in the PANTHER 19.0 reference tree."""

from collections import Counter, defaultdict
from functools import reduce
from pathlib import Path
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)

release = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
family = "PTHR12899"
tree = release.tree(family)
msa = release.alignment(family)
sequences = {
    name.rsplit("UniProtKB=", 1)[-1]: s for name, s in release.sequences(family).items()
}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
anchor = embed_row(msa[nodes["Q9H0U6"]], sequences["Q9H0U6"])
for pos in (86, 173):
    col = column_of_position(anchor, pos)
    if col is None:
        print("human position", pos, "outside release alignment", sep="\t")
        continue
    counts = Counter(msa[node][col] for node in nodes.values())
    print(
        "human position",
        pos,
        "column",
        col + 1,
        "leaves",
        len(nodes),
        " ".join(f"{letter}={n}" for letter, n in sorted(counts.items())),
        sep="\t",
    )
    for acc in ("Q9H0U6", "P0C018", "Q8LDK5", "Q9SX68", "Q9LJA1", "F4HUG8"):
        node = nodes[acc]
        print(
            acc,
            tree.subfamily_of[node],
            tree.ptn_of[node],
            f"human {pos}",
            msa[node][col],
            sep="\t",
        )

# Include the release's gene identifiers so the experimental Arabidopsis loci can
# be placed without interpreting a subfamily name as a localization.
groups = defaultdict(list)
for acc, node in sorted(nodes.items()):
    leaf = tree.leaf(node)
    sf = tree.subfamily_of[node]
    groups[sf].append(node)
    print("leaf", acc, leaf.organism, leaf.gene_id, sf, tree.ptn_of[node], sep="\t")


def composition(leaves):
    counts = Counter(tree.subfamily_of[n] for n in leaves)
    return ",".join(f"{s}={count}" for s, count in sorted(counts.items())) or "none"


for sf, members in sorted(groups.items()):
    ancestor = reduce(tree.mrca, members)
    parent = tree.nodes[ancestor].parent
    sisters = (
        [
            n
            for child in tree.nodes[parent].children
            if child != ancestor
            for n in tree.leaves_below(child)
        ]
        if parent
        else []
    )
    print(
        "subfamily",
        sf,
        len(members),
        tree.ptn_of[ancestor],
        "MRCA leaves",
        len(tree.leaves_below(ancestor)),
        "sister subfamilies",
        composition(sisters),
        sep="\t",
    )

for ptn in ("PTN000307352", "PTN008543881", "PTN000984937", "PTN001402584"):
    members = tree.leaves_below(tree.an_of[ptn])
    print(
        "gain",
        ptn,
        "leaves",
        len(members),
        "subfamilies",
        composition(members),
        sep="\t",
    )
