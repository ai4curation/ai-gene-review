"""Summarize the SFTA2 reference tree and join its PTNs to the PAINT node GAF."""
from pathlib import Path
from ai_gene_review.etl.panther_paint import parse_ibd_gaf
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR38500")
gaf = Path(".cache/panther/paint-19.0-2026-08-28/IBD.gaf")
with gaf.open() as handle:
    assertions = parse_ibd_gaf(handle)
leaves = tree.leaves_below(tree.root)
print("PANTHER", release.manifest()["release"], "PTHR38500")
print("Tree nodes:", len(tree.nodes))
print("Leaves:", len(leaves))
print("Species:", len({tree.leaf(node).organism for node in leaves}))
print("PAINT node annotations:", sum(len(assertions.get(ptn, [])) for ptn in tree.ptn_of.values()))
print("Node | Species | Accession")
for node, ptn in tree.ptn_of.items():
    leaf = tree.leaf(node) if node in leaves else None
    print(ptn, leaf.organism if leaf else "internal", leaf.accession if leaf else "-", sep=" | ")
