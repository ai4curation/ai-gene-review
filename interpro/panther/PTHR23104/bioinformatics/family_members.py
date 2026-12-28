"""Report all subfamily sizes and mammalian representatives in the pinned PANTHER tree."""
import csv
from collections import Counter
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR23104"
db = Path(".cache/panther_release/PANTHER19.0.sqlite")
tree = PantherRelease(db).tree(family)
folder = Path(__file__).resolve().parents[1]
with (folder / f"{family}-entries.csv").open() as handle:
    reviewed = {r["id"]: r for r in csv.DictReader(handle)}
counts = Counter()
representatives = []
for key, node in tree.nodes.items():
    if not node.long_id:
        continue
    organism, gene_id, uniprot = node.long_id.split("|", 2)
    accession = uniprot.split("=", 1)[1]
    sf = tree.subfamily_of[key]
    counts[sf] += 1
    if organism in ("XENLA", "XENTR") and sf in ("PTHR23104:SF14", "PTHR23104:SF16"):
        representatives.append((sf, accession, organism, gene_id, tree.ptn_of[key], reviewed.get(accession, {}).get("subfamily", "")))
    if accession in reviewed and organism in ("HUMAN", "MOUSE", "RAT"):
        representatives.append((sf, accession, organism, reviewed[accession]["gene"], tree.ptn_of[key], reviewed[accession]["subfamily"]))
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["subfamily", "leaves", "representative", "organism", "symbol", "release leaf", "InterPro subfamily"])
for sf, count in sorted(counts.items()):
    members = sorted(row[1:] for row in representatives if row[0] == sf)
    for fields in members or [("",) * 5]:
        writer.writerow([sf, count, *fields])
