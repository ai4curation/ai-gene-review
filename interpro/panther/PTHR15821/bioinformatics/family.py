"""Summarize the release-19 MN1 tree. Run from the repository root."""
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree("PTHR15821")
root = tree.nodes[tree.root]
leaves = tree.leaves_below(root.an)
print(f"Root {tree.ptn_of[root.an]} ({root.taxon}): {len(leaves)} protein sequences.")
for branch in root.children:
    accessions = [tree.nodes[k].long_id.split("UniProtKB=")[-1] for k in tree.leaves_below(branch)]
    noun = "leaf" if len(accessions) == 1 else "leaves"
    print(f"Root branch {tree.ptn_of[branch]}: {len(accessions)} {noun} including {accessions[0]}.")
for subfamily, count in sorted(Counter(tree.subfamily_of[k] for k in leaves).items()):
    print(f"Subfamily {subfamily} contains {count} leaves.")
for leaf in leaves:
    print(tree.ptn_of[leaf], tree.subfamily_of[leaf], tree.nodes[leaf].long_id, sep="\t")
