"""Summarize MIC13 leaf sequences and focal residues in the PANTHER 19.0 alignment."""
from collections import Counter
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

db = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
family = "PTHR31816"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {key.split("UniProtKB=")[-1]: seq for key, seq in db.sequences(family).items()}
leaves = {tree.leaf(node).accession: node for node in alignment if not tree.nodes[node].children}
subfamilies = Counter(tree.subfamily_of[node] for node in leaves.values())
for name, count in sorted(subfamilies.items()):
    print("subfamily", name, count, sep="\t")
for accession, node in sorted(leaves.items()):
    leaf = tree.leaf(node)
    print("leaf", accession, leaf.organism, tree.ptn_of[node], tree.subfamily_of[node], sep="\t")

for accession, positions in (("Q5XKP0", (15,19,84,85)), ("Q9VVH3", (90,))):
    anchor = alignment[leaves[accession]]
    for column, site in enumerate(embed_row(anchor, sequences[accession])):
        if not site or not site[1] or site[0] not in positions:
            continue
        counts = Counter(alignment[node][column] for node in leaves.values())
        examples = [f"{ac}={alignment[leaves[ac]][column]}" for ac in ("Q5XKP0","Q9VVH3","A0A0B4K829","B3RU56")]
        print("residue", accession, site[0], anchor[column], column+1,
              ",".join(f"{aa}={n}" for aa,n in sorted(counts.items())), *examples, sep="\t")

paired = [(a,b) for a,b in zip(alignment[leaves["Q5XKP0"]],alignment[leaves["Q9VVH3"]])
          if a.isalpha() and b.isalpha()]
print("identity", "Q5XKP0", "Q9VVH3", sum(a == b for a,b in paired), len(paired), sep="\t")
