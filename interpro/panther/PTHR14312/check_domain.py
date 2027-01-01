"""Summarize alignment coverage of the DimB bZIP domain in PANTHER 19."""
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR14312"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
full = release.sequences(family)
anchor = release.locate_accession("Q54ER9")[0][1]
# UniProt Q54ER9 (sequence version 1), FT DOMAIN 113..176, bZIP.
domain = full[tree.nodes[anchor].long_id][112:176]
row = alignment[anchor]
offset = row.replace("-", "").upper().index(domain)
columns = [i for i, letter in enumerate(row) if letter != "-"][offset:offset + len(domain)]
seed_mrca = release.locate_node("PTN002682519")[1]
parent = tree.nodes[seed_mrca].parent
for node in [tree.root, *tree.nodes[tree.root].children, parent, *tree.nodes[parent].children]:
    leaves = tree.leaves_below(node)
    coverage = [sum(alignment[leaf][c] != "-" for c in columns) for leaf in leaves]
    matches = [sum(alignment[leaf][c].upper() == row[c].upper() for c in columns) for leaf in leaves]
    print(tree.ptn_of[node], len(leaves), min(coverage), max(coverage),
          min(matches), max(matches), sep="\t")
print("human leaves", sum(tree.nodes[n].long_id.startswith("HUMAN|") for n in tree.leaves_below(tree.root)))
print("P0CG43 placements", release.locate_accession("P0CG43"))
