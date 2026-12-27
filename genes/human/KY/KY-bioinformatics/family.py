"""Tabulate PTHR46333 leaves and the scope of its two non-root PAINT nodes."""
import csv
import sys
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree("PTHR46333")
muscle = set(tree.leaves_below(tree.an_of["PTN002923153"]))
septum = set(tree.leaves_below(tree.an_of["PTN005297801"]))
leaves = tree.leaves_below(tree.root)
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "species", "gene", "leaf", "subfamily", "PTN002923153", "PTN005297801"])
for node in sorted(leaves, key=lambda n: tree.leaf(n).accession):
    leaf = tree.leaf(node)
    writer.writerow([leaf.accession, leaf.organism, leaf.gene_id, tree.ptn_of[node], tree.subfamily_of[node],
                     "inside" if node in muscle else "outside", "inside" if node in septum else "outside"])
for tag, nodes in [("family", leaves), ("PTN002923153", muscle), ("PTN005297801", septum)]:
    counts = Counter(tree.subfamily_of[node] for node in nodes)
    writer.writerow(["# " + tag, "leaves=" + str(len(nodes)),
                     "species=" + str(len({tree.leaf(node).organism for node in nodes})),
                     *[f"{sf}={counts[sf]}" for sf in sorted(counts)]])

duplication = tree.an_of["PTN002475869"]
for branch in (duplication, *tree.nodes[duplication].children):
    node = tree.nodes[branch]
    descendants = tree.leaves_below(branch)
    counts = Counter(tree.subfamily_of[leaf] for leaf in descendants)
    species = sorted({tree.leaf(leaf).organism for leaf in descendants})
    writer.writerow([
        "# branch " + tree.ptn_of[branch], node.event,
        "parent=" + tree.ptn_of[node.parent], "leaves=" + str(len(descendants)),
        *[f"{sf}={counts[sf]}" for sf in sorted(counts)], ",".join(species),
    ])
