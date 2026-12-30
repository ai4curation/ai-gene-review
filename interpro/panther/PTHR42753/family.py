"""Summarize clade membership and ProRS/mL39 interface alignment columns in PANTHER 19.0."""

from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
)

family = "PTHR42753"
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
for acc, position in (("Q9NYK5",64),("P16659",443)):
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

for node in ("PTN000154976","PTN000154977","PTN000154981","PTN000155068","PTN001688907"):
    members = [acc for acc, an in leaves.items() if node in {tree.ptn_of[a] for a in tree.lineage(an)}]
    assert members, node
    counts = Counter(tree.subfamily_of[leaves[acc]] for acc in members)
    print("clade", node, len(members), ", ".join(f"{k}={n}" for k,n in sorted(counts.items())), sep="\t")

for a,b in (("Q7L3T8","P16659"), ("Q7L3T8","Q9NYK5"), ("Q7L3T8","Q9VZY9")):
    aligned = [(x,y) for x,y in zip(alignment[leaves[a]],alignment[leaves[b]]) if x != "-" and y != "-"]
    exact = sum(x==y for x,y in aligned)
    print("paired columns",a,b,len(aligned),exact,f"{100*exact/len(aligned):.1f}%",sep="\t")
