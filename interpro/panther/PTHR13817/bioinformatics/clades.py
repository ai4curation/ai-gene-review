"""Report release-19 composition of the curated gains and proposed pruning nodes."""
from collections import Counter
import csv
from pathlib import Path
import sys

from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR13817"
folder = Path("interpro/panther") / family
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
with (folder / f"{family}-paint.tsv").open() as stream:
    nodes = {row["node"] for row in csv.DictReader(stream, delimiter="\t")}
# These are the candidate exclusions examined in the M-band assessment.
nodes.update(["PTN002675033", "PTN008551802", "PTN002675057"])
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["node", "release family", "taxon", "leaves", "subfamily counts", "human accessions"])
for ptn in sorted(nodes):
    if ptn not in tree.an_of:
        resolved = release.locate_node(ptn)
        writer.writerow([ptn, resolved[0] if resolved else "unmapped", "-", "-", "-", "-"])
        continue
    node = tree.an_of[ptn]
    leaves = tree.leaves_below(node)
    counts = Counter(tree.subfamily_of[n] for n in leaves)
    members = sorted(tree.leaf(n).accession for n in leaves if tree.leaf(n).organism == "HUMAN")
    writer.writerow([ptn, family, tree.nodes[node].taxon, len(leaves),
                     ",".join(f"{key}={n}" for key, n in sorted(counts.items())), ",".join(members) or "none"])
