"""Summarize the three LEO1 subfamilies in PANTHER 19.0 and their experimental PAINT seed placements."""
import csv
from collections import defaultdict
from pathlib import Path
import sys

import yaml
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR23146"
tree = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite")).tree(family)
members = defaultdict(list)
for node in tree.leaves_below(tree.root):
    members[tree.subfamily_of[node]].append(tree.leaf(node).accession)
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
for subfamily, accessions in sorted(members.items()):
    row = [subfamily, len(accessions)]
    if len(accessions) <= 3:
        row.append(",".join(sorted(accessions)))
    out.writerow(row)
phylo = yaml.safe_load(Path("genes/human/LEO1/LEO1-phylo.yaml").read_text())
for entry in phylo["trees"][0]["rows"]:
    out.writerow([entry["term"]["id"], entry["with_from"]])
for seed in phylo["trees"][0]["seeds"]:
    out.writerow(["seed", seed["id"], seed["accession"], seed["subfamily"], seed["leaf"]])
