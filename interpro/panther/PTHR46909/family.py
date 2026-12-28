"""Summarize clade membership and human bL36m zinc and RNA contacts in PANTHER 19.0."""

from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR46909"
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
for position in (76, 79, 92, 98, 88):
    acc = "Q9P0J6"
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

root = tree.lineage(leaves["Q9P0J6"])[0]
for node in [tree.ptn_of[an] for an in (root, *tree.nodes[root].children)]:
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

for human_site, yeast_site in ((76, 66), (79, 69), (92, 82), (98, 88)):
    columns = []
    for accession, position in (("Q9P0J6", human_site), ("O14464", yeast_site)):
        row = alignment[leaves[accession]]
        index = column_of_position(embed_row(row, sequences[accession]), position)
        assert index is not None and row[index] == sequences[accession][position - 1]
        columns.append(index + 1)
    assert columns[0] == columns[1]
    print("aligned zinc ligand", human_site, yeast_site, columns[0], sep="\t")
for first, second in (("H2QQL3", "A0A2I3SMZ1"), ("G3RLA0", "A0A2I2YN61")):
    a, b = sequences[first], sequences[second]
    changes = [f"{x}{index}{y}" for index, (x, y) in enumerate(zip(a, b, strict=True), 1) if x != y]
    print("ape paralog comparison", first, second, len(a), len(changes), ",".join(changes), sep="\t")
