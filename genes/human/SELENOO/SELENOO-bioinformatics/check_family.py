"""Run from the repository root against its PANTHER 19.0 release database."""
from collections import Counter
from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position

family = "PTHR12153"
release = PantherRelease()
tree = release.tree(family)
alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
leaves = tree.leaves_below(tree.root)
human = next(n for n in leaves if tree.leaf(n).accession == "Q9BVL4")
positions = (338, 348)
columns = [column_of_position(alignment.embedding(human), pos) for pos in positions]
assert all(col is not None and alignment.rows[human][col] == "D" for col in columns)

print("# PANTHER release", release.manifest()["release"], family)
print("subfamily\tleaf\tmember\tQ9BVL4_D338_column\tQ9BVL4_D348_column")
for node in sorted(leaves, key=lambda n: (tree.subfamily_of[n], tree.nodes[n].long_id)):
    residues = [alignment.rows[node][col] for col in columns]
    print(tree.subfamily_of[node], tree.ptn_of[node], tree.nodes[node].long_id, *residues, sep="\t")
for subfamily, size in sorted(Counter(tree.subfamily_of[n] for n in leaves).items()):
    print(f"# {subfamily}: {size} leaves")
