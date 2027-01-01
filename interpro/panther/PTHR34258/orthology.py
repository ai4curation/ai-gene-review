"""Print the ARMH1 root and the relationship between human and bovine PANTHER 19.0 leaves."""
from ai_gene_review.etl.panther_release import PantherRelease

family_id = "PTHR34258"
release = PantherRelease()
tree = release.tree(family_id)
if tree is None:
    raise ValueError(f"Missing {family_id} in the release database")

nodes = {}
for accession in ("Q6PIY5", "A7MBF6"):
    [node] = [node for family, node in release.locate_accession(accession) if family == family_id]
    nodes[accession] = node

ancestor = tree.mrca(nodes["Q6PIY5"], nodes["A7MBF6"])
comparisons = {"family root": tree.root, "human-bovine ancestor": ancestor, **nodes}
print("node\trole\ttaxon\tevent\tleaves\tspecies\tsubfamilies")
for role, node_id in comparisons.items():
    node = tree.nodes[node_id]
    leaves = tree.leaves_below(node_id)
    species = {tree.leaf(leaf).organism for leaf in leaves}
    subfamilies = sorted({tree.subfamily_of[leaf] for leaf in leaves})
    print(tree.ptn_of[node_id], role, node.taxon, node.event, len(leaves), len(species),
          ",".join(subfamilies), sep="\t")
