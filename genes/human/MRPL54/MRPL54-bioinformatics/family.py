"""Look up PTHR28595 sequence membership, clade sizes and the human interface columns in PANTHER 19."""

from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)

db = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
family = "PTHR28595"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {
    k.rsplit("UniProtKB=", 1)[-1]: seq for k, seq in db.sequences(family).items()
}
leaves = tree.leaves_below(tree.root)
by_protein = {tree.leaf(n).accession: n for n in leaves}
anchor = embed_row(alignment[by_protein["Q6P161"]], sequences["Q6P161"])
positions = (58, 77, 78, 122)
columns = [column_of_position(anchor, p) for p in positions]
for p, col in zip(positions, columns):
    counts = Counter(alignment[n][col] for n in leaves)
    print(
        "position",
        p,
        "column",
        col + 1,
        "residues",
        ", ".join(f"{k}={v}" for k, v in sorted(counts.items())),
        sep="\t",
    )
for node in [tree.root, *tree.nodes[tree.root].children]:
    print(
        "clade",
        tree.ptn_of[node],
        tree.nodes[node].taxon,
        len(tree.leaves_below(node)),
        sep="\t",
    )
for acc, n in sorted(by_protein.items()):
    print(
        "member",
        acc,
        tree.ptn_of[n],
        tree.leaf(n).organism,
        tree.leaf(n).gene_id,
        tree.subfamily_of[n],
        *(alignment[n][col] for col in columns),
        sep="\t",
    )
