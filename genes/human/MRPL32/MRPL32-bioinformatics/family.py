"""Look up PTHR21026 sequence membership, clade sizes and the human interface columns in PANTHER 19."""

from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    column_of_position,
    embed_row,
)

db = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
family = "PTHR21026"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {
    k.rsplit("UniProtKB=", 1)[-1]: seq for k, seq in db.sequences(family).items()
}
leaves = tree.leaves_below(tree.root)
by_protein = {tree.leaf(n).accession: n for n in leaves}
anchor = embed_row(alignment[by_protein["Q9BYC8"]], sequences["Q9BYC8"])
positions = (110, 113, 123, 126)
columns = [column_of_position(anchor, pos) for pos in positions]
print(
    "human cysteine tetrad",
    *positions,
    "alignment columns",
    *(c + 1 for c in columns),
    sep="\t",
)
for node in (tree.ptn_of[tree.root], "PTN001464365"):
    print("clade", node, len(tree.leaves_below(tree.an_of[node])), sep="\t")
totals = Counter()
intact = Counter()
for acc, leaf in sorted(by_protein.items()):
    sf = tree.subfamily_of[leaf]
    motif = "".join(alignment[leaf][col] for col in columns)
    full = sequences[acc]
    totals[sf] += 1
    intact[sf] += motif == "CCCC"
    print(
        "member",
        acc,
        tree.ptn_of[leaf],
        tree.leaf(leaf).organism,
        tree.leaf(leaf).gene_id,
        sf,
        motif,
        len(full),
        full.count("C"),
        sep="\t",
    )
for sf in sorted(totals):
    print("intact tetrad", sf, intact[sf], totals[sf], sep="\t")
print("intact tetrad", "family", sum(intact.values()), sum(totals.values()), sep="\t")
