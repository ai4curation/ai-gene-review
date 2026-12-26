"""Map human uL18m residues and branch assignments in the PANTHER 19.0 reference tree."""

from collections import Counter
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
