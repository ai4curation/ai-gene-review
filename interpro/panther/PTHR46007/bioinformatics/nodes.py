"""Locate published PAINT nodes and summarize the release branches used in the family assessment."""
import csv
from collections import Counter
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
family = "PTHR46007"
paint = Path(__file__).resolve().parents[1] / f"{family}-paint.tsv"
with paint.open() as handle:
    nodes = {row["node"] for row in csv.DictReader(handle, delimiter="\t")}
nodes.update(["PTN005270595", "PTN008178568", "PTN008702765", "PTN005270604", "PTN000980589", "PTN008702730"])
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["node", "release family", "event", "taxon", "leaves", "leaf subfamilies"])
for node in sorted(nodes):
    owner, an = release.locate_node(node)
    tree = release.tree(owner)
    ids = tree.leaves_below(an)
    sets = Counter(tree.subfamily_of[leaf].split(":")[-1] for leaf in ids)
    out.writerow([node, owner, tree.nodes[an].event, tree.nodes[an].taxon, len(ids),
                  "|".join(f"{sf}={n}" for sf,n in sorted(sets.items()))])
