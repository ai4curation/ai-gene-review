"""Measure family breadth and identity in the PANTHER 19.0 release alignment."""
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

db = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
family = "PTHR13333"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {}
species = set()
subfamilies = Counter()
for node, aligned in alignment.items():
    if tree.nodes[node].children:
        continue
    leaf = tree.leaf(node)
    sequences[leaf.accession] = aligned
    species.add(leaf.organism)
    subfamilies[tree.subfamily_of[node]] += 1
    print("leaf", tree.ptn_of[node], leaf.organism, leaf.accession, tree.subfamily_of[node], sep="\t")

print("release", "19.0", family, len(sequences), "leaves", len(species), "species", sep="\t")
for subfamily, count in sorted(subfamilies.items()):
    print("subfamily", subfamily, count, sep="\t")
fish = ("H2MVK3", "Q32LQ2", "H2MPF8", "A0A8M1PZ80")
pairs = [("Q8WWC4", partner) for partner in ("P38300", "Q9W0X3", *fish)]
for left, right in [*pairs, (fish[0], fish[1]), (fish[2], fish[3])]:
    columns = [(x.upper(), y.upper()) for x, y in zip(sequences[left], sequences[right], strict=True)
               if x.isalpha() and y.isalpha()]
    matches = sum(x == y for x, y in columns)
    print("identity", left, right, matches, len(columns), f"{100 * matches / len(columns):.1f}%", sep="\t")
