"""Recover WSCD leaf and ancestor IDs and check PAINT coverage against a positive control."""

from argparse import ArgumentParser
from collections import defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease

parser = ArgumentParser(description=__doc__)
parser.add_argument("release_db", type=Path)
parser.add_argument("ibd_gaf", type=Path)
args = parser.parse_args()
release = PantherRelease(args.release_db)
assert release.manifest()["release"] == "19.0"
tree = release.tree("PTHR45964")
leaves = {}
for acc in ("Q7Q297", "Q9VXV9", "Q80XH4", "D4PHA7"):
    [(family, node)] = release.locate_accession(acc)
    assert family == tree.family and tree.is_leaf(node)
    leaves[acc] = node
    print(acc, tree.ptn_of[node], tree.subfamily_of[node])
for acc in ("Q9VXV9", "Q80XH4", "D4PHA7"):
    node = tree.mrca(leaves["Q7Q297"], leaves[acc])
    print("Q7Q297", acc, tree.ptn_of[node], tree.nodes[node].event, tree.nodes[node].taxon or "-")

rows = defaultdict(list)
with args.ibd_gaf.open() as gaf:
    for line in gaf:
        if line.startswith("!"):
            continue
        db, ptn, _, _, term, _, evidence, *_ = line.split("\t")
        if db == "PANTHER":
            rows[ptn].append((term, evidence))
for family in ("PTHR45964", "PTHR32295"):
    tree = release.tree(family)
    assert len(tree.ptn_of) == len(tree.nodes)
    matches = [(ptn, term, ev) for ptn in tree.ptn_of.values() for term, ev in rows[ptn]]
    print(family, len(tree.nodes), "nodes,", len(matches), "GAF rows")
    if family == "PTHR32295":
        control = ("PTN002087665", "GO:0009834", "IBD")
        assert control in matches
        print(*control)
