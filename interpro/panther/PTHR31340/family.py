"""Summarize the PTHR31340 tree and aligned sites from the PANTHER 19 release."""

from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

db = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
family = "PTHR31340"
tree = db.tree(family)
alignment = db.alignment(family)
leaves = [n for n in alignment if not tree.nodes[n].children]
(human,) = [n for n in leaves if tree.leaf(n).accession == "Q9BQP7"]
(sequence,) = [
    seq for key, seq in db.sequences(family).items() if key.endswith("UniProtKB=Q9BQP7")
]


def emit(*values):
    print(*values, sep="\t")


for node, identifier in tree.ptn_of.items():
    if identifier not in {"PTN002832011", "PTN001583233"}:
        continue
    for child in [node, *tree.nodes[node].children]:
        members = [tree.leaf(n) for n in tree.leaves_below(child)]
        emit(
            "node",
            tree.ptn_of[child],
            len(members),
            len({m.organism for m in members}),
            ",".join(sorted(m.accession for m in members)),
        )
for group in sorted({tree.subfamily_of[n] for n in leaves}):
    emit(
        "subfamily",
        group,
        ",".join(
            sorted(
                tree.leaf(n).accession for n in leaves if tree.subfamily_of[n] == group
            )
        ),
    )
for column, position in enumerate(embed_row(alignment[human], sequence)):
    if not position or not position[1] or position[0] not in {173, 238, 251, 253, 266}:
        continue
    for group in ["all", *sorted({tree.subfamily_of[n] for n in leaves})]:
        subset = [n for n in leaves if group == "all" or tree.subfamily_of[n] == group]
        counts = Counter(alignment[n][column] for n in subset)
        emit(
            "MGME1 site",
            position[0],
            column + 1,
            group,
            ",".join(f"{aa}={counts[aa]}" for aa in sorted(counts)),
        )
