"""Summarize clade membership and two human mL50 interface positions in PANTHER 19.0."""

from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR31542"
db = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {
    name.split("UniProtKB=")[-1]: seq for name, seq in db.sequences(family).items()
}
leaves = {
    tree.leaf(an).accession: an for an in alignment if not tree.nodes[an].children
}
groups = defaultdict(list)
for acc, an in leaves.items():
    groups[tree.subfamily_of[an]].append(acc)
for sf, members in sorted(groups.items()):
    lengths = [len(sequences[a]) for a in members]
    organisms = sorted({tree.leaf(leaves[a]).organism for a in members})
    print(
        "subfamily",
        sf,
        len(members),
        len(organisms),
        f"{min(lengths)}-{max(lengths)} aa",
        ",".join(organisms),
        sep="\t",
    )
for acc, an in sorted(leaves.items()):
    nodes = [tree.ptn_of[a] for a in tree.lineage(an)]
    print(
        "leaf",
        acc,
        tree.leaf(an).organism,
        tree.subfamily_of[an],
        len(sequences[acc]),
        ",".join(nodes),
        sep="\t",
    )
for acc, position in [("Q8N5N7", 112), ("Q8N5N7", 115)]:
    an = leaves[acc]
    index = column_of_position(embed_row(alignment[an], sequences[acc]), position)
    assert index is not None and alignment[an][index] == sequences[acc][position - 1]
    for group, accessions in [("family", leaves), *sorted(groups.items())]:
        counts = Counter(alignment[leaves[a]][index] for a in accessions)
        print(
            "site",
            acc,
            position,
            index + 1,
            group,
            len(accessions),
            " ".join(f"{r}:{n}" for r, n in sorted(counts.items())),
            sep="\t",
        )

for node in ("PTN001268005", "PTN001268006", "PTN002834873"):
    members = [
        acc
        for acc, an in leaves.items()
        if node in {tree.ptn_of[a] for a in tree.lineage(an)}
    ]
    assert members, node
    counts = Counter(tree.subfamily_of[leaves[acc]] for acc in members)
    print(
        "clade",
        node,
        len(members),
        ", ".join(f"{sf}={n}" for sf, n in sorted(counts.items())),
        sep="\t",
    )

for comparator in ("Q02204", "P53724"):
    print("yeast comparator", comparator, "present" if comparator in leaves else "absent", sep="\t")
