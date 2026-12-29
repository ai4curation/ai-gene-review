"""Look up PTHR36427 sequence membership, clade sizes and the human interface columns in PANTHER 19."""

from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)

db = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
family = "PTHR36427"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {
    k.rsplit("UniProtKB=", 1)[-1]: seq for k, seq in db.sequences(family).items()
}
leaves = tree.leaves_below(tree.root)
by_protein = {tree.leaf(n).accession: n for n in leaves}
anchor = embed_row(alignment[by_protein["Q9BYD6"]], sequences["Q9BYD6"])
for acc in ("Q9BYD6", "Q04599", "P0A7L0", "Q9LY66", "Q8RWT4", "Q9LE95", "A6QPQ5"):
    if acc in by_protein:
        n = by_protein[acc]
        print(
            "member",
            acc,
            tree.ptn_of[n],
            tree.leaf(n).gene_id,
            tree.leaf(n).organism,
            tree.subfamily_of[n],
            sep="\t",
        )
for node in (
    tree.ptn_of[tree.root],
    "PTN008670082",
    "PTN008670049",
    "PTN000753664",
    "PTN008670050",
    "PTN002350131",
):
    subset = tree.leaves_below(tree.an_of[node])
    named = sorted(
        tree.leaf(n).accession
        for n in subset
        if tree.leaf(n).accession
        in {"Q9BYD6", "Q04599", "P0A7L0", "Q9LY66", "Q8RWT4", "Q9LE95"}
    )
    print("clade", node, len(subset), ",".join(named) or "-", sep="\t")
for sf, count in sorted(Counter(tree.subfamily_of[n] for n in leaves).items()):
    print("subfamily", sf, count, sep="\t")
for position in (211, 292):
    col = column_of_position(anchor, position)
    counts = Counter(alignment[n][col] for n in leaves)
    print(
        "Q9BYD6",
        position,
        "column",
        col + 1,
        "leaves",
        len(leaves),
        "residue counts",
        ",".join(f"{aa}={n}" for aa, n in sorted(counts.items())),
        sep="\t",
    )
    for acc in ("Q04599", "P0A7L0", "Q9LY66", "Q8RWT4", "Q9LE95"):
        print(
            "aligned",
            acc,
            "Q9BYD6 position",
            position,
            alignment[by_protein[acc]][col],
            sep="\t",
        )
