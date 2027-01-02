"""Map the two canonical human BEN domains onto the PANTHER 19.0 release tree."""
from functools import reduce

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

release = PantherRelease()
family = "PTHR47305"
tree = release.tree(family)
alignment = release.alignment(family)
sequences = release.sequences(family)
human = tree.find_leaf("UniProtKB:Q8NDZ0")
human_row = alignment[human]
embedding = embed_row(human_row, sequences[tree.nodes[human].long_id])
domains = [
    [i for i, (position, certain) in enumerate(embedding) if certain and start <= position <= end]
    for start, end in [(483, 582), (667, 765)]
]
leaves = tree.leaves_below(tree.root)
for subfamily in sorted({tree.subfamily_of[n] for n in leaves}):
    members = [n for n in leaves if tree.subfamily_of[n] == subfamily]
    ancestor = reduce(tree.mrca, members)
    total = len(tree.leaves_below(ancestor))
    print(f"{subfamily} has {len(members)} leaves. Its MRCA {tree.ptn_of[ancestor]} has {total} descendants.")
print()
print("Leaf | Subfamily | Full length | BEN1 occupied/assessable | BEN2 occupied/assessable")
for n in leaves:
    name = tree.nodes[n].long_id
    covered = [f"{sum(alignment[n][i] != '-' for i in cols)}/{len(cols)}" for cols in domains]
    print(" | ".join([name, tree.subfamily_of[n], str(len(sequences[name])), *covered]))
print()
for node in ["PTN008715933", "PTN000261772"]:
    node_family, local_id = release.locate_node(node)
    print(f"{node} maps to {node_family} node {local_id}.")
for other_family, node in release.locate_accession("Q9UN30"):
    print(f"SCML1 Q9UN30 maps to {other_family} {release.tree(other_family).subfamily_of[node]}.")
