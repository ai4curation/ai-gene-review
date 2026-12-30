"""Report sampled subfamilies, duplication nodes and leaves from the PANTHER 19.0 tree."""
from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease

tree = PantherRelease().tree("PTHR38650")
if tree is None:
    raise ValueError("PTHR38650 is missing from the release database")

print("node\tevent\ttaxon\taccession\tSF1_leaves\tSF4_leaves")
for node_id in tree.lineage(tree.root) + sorted(set(tree.nodes) - {tree.root}):
    node = tree.nodes[node_id]
    leaf = tree.leaf(node_id) if tree.is_leaf(node_id) else None
    counts = Counter(tree.subfamily_of[n] for n in tree.leaves_below(node_id))
    print(tree.ptn_of[node_id], node.event, leaf.organism if leaf else node.taxon,
          leaf.accession if leaf else "-", counts["PTHR38650:SF1"], counts["PTHR38650:SF4"], sep="\t")
