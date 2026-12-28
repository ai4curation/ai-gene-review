"""Print PTHR34924 leaves and the two ortholog comparisons in the source observations."""
from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    pairwise_alignment_stats,
)

release = PantherRelease(DEFAULT_DB)
tree = release.tree("PTHR34924")
alignment = release.alignment("PTHR34924")
print(tree.nodes[tree.root], tree.ptn_of[tree.root])
for node, data in tree.nodes.items():
    if not data.children:
        print(tree.ptn_of[node], tree.subfamily_of[node], data.long_id)

human = tree.find_leaf("UniProtKB:A6NJV1")
for accession in ("Q9DAS2", "Q3SZR5"):
    ortholog = tree.find_leaf(f"UniProtKB:{accession}")
    ancestor = tree.mrca(human, ortholog)
    node = tree.nodes[ancestor]
    stats = pairwise_alignment_stats(alignment[human], alignment[ortholog])
    print("A6NJV1", accession, tree.ptn_of[ancestor], node.event, node.taxon, stats)
