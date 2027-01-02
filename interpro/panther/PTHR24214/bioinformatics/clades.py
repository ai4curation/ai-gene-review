"""Tabulate PANTHER 19 node placements for the assertions in the family's PAINT file."""
from collections import Counter
import csv
from pathlib import Path
import sys

from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR24214"
directory = Path(__file__).resolve().parents[1]
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
with (directory / f"{family}-paint.tsv").open() as stream:
    nodes = {row["node"] for row in csv.DictReader(stream, delimiter="\t")}
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["node", "release family", "event", "taxon", "leaves", "subfamily counts", "human accessions"])
for ptn in sorted(nodes):
    location = release.locate_node(ptn)
    if location is None:
        raise ValueError(f"Could not locate {ptn} in release 19")
    release_family, node = location
    tree = release.tree(release_family)
    leaves = tree.leaves_below(node)
    counts = Counter(tree.subfamily_of[n] for n in leaves)
    members = sorted(tree.leaf(n).accession for n in leaves if tree.leaf(n).organism == "HUMAN")
    description = tree.nodes[node]
    writer.writerow([ptn, release_family, description.event, description.taxon or "unassigned",
                     len(leaves), ",".join(f"{key}={n}" for key, n in sorted(counts.items())),
                     ",".join(members) or "none"])
