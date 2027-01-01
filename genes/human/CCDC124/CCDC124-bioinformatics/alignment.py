"""Compare the structurally assigned human W39 contact in PANTHER release 19."""
from collections import Counter

from Bio import SeqIO
from ai_gene_review.etl.panther_release import PantherRelease


family = "PTHR21680"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
leaves = tree.leaves_below(tree.root)
human = next(leaf for leaf in leaves if tree.nodes[leaf].long_id.endswith("=Q96CT7"))
record = SeqIO.read("genes/human/CCDC124/CCDC124-uniprot.txt", "swiss")
anchor = "EDAYWK"
assert str(record.seq[34:40]) == anchor and alignment[human].count(anchor) == 1
column = alignment[human].index(anchor) + anchor.index("W")

for subfamily in sorted({tree.subfamily_of[leaf] for leaf in leaves}):
    members = [leaf for leaf in leaves if tree.subfamily_of[leaf] == subfamily]
    counts = Counter(alignment[leaf][column] for leaf in members)
    print(subfamily, len(members), dict(sorted(counts.items())))
    for leaf in members:
        identifier = tree.nodes[leaf].long_id
        if len(members) == 2 or identifier.startswith(("ARATH|", "SCHPO|", "HUMAN|")):
            print(identifier, alignment[leaf][column - 4:column + 4], tree.ptn_of[leaf])

for leaf in leaves:
    if alignment[leaf][column] == "-":
        print("Gap:", tree.nodes[leaf].long_id)

for group in sorted({tree.subfamily_of[leaf] for leaf in leaves}):
    members = [leaf for leaf in leaves if tree.subfamily_of[leaf] == group]
    ancestor = members[0]
    for leaf in members[1:]:
        ancestor = tree.mrca(ancestor, leaf)
    print(f"{group} MRCA {tree.ptn_of[ancestor]}: {len(members)} members, {len(tree.leaves_below(ancestor))} descendant leaves.")
