"""Summarize clade membership and human mL55 RNA contacts in PANTHER 19.0."""

from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR34095"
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
for position in (42, 63, 90, 115):
    acc = "Q7Z7F7"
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

root = tree.lineage(leaves["Q7Z7F7"])[0]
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

human = "Q7Z7F7"
human_row = alignment[leaves[human]]
mapping = embed_row(human_row, sequences[human])
assert mapping is not None
for accession, an in sorted(leaves.items()):
    row = alignment[an]
    positions = [p for (p, certain), aa in zip(mapping, row) if certain and p and 34 <= p <= 125 and aa != "-"]
    if not positions:
        raise ValueError(f"No unambiguous aligned positions in {accession}")
    aligned_residues = [
        row[column_of_position(mapping, position)] for position in (42, 63, 90, 115)
    ]
    print(
        "ordered human overlap", accession, tree.leaf(an).organism, len(sequences[accession]),
        len(positions), min(positions), max(positions),
        *("gap" if residue == "-" else residue for residue in aligned_residues),
        sep="\t",
    )
