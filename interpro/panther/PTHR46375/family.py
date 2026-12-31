"""Print PANTHER 19.0 leaf assignments and aligned human KBTBD13 sites."""
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree("PTHR46375")
alignment = release.alignment("PTHR46375")
human, = [node for node in alignment if not tree.nodes[node].children and tree.leaf(node).accession == "C9JR72"]
reference = alignment[human]
full, = [sequence for name, sequence in release.sequences("PTHR46375").items() if name.endswith("=C9JR72")]
positions = embed_row(reference, full)
assert positions is not None
sites = []
for number in (367, 408):
    column, = [col for col, (mapped, certain) in enumerate(positions) if mapped == number and certain]
    sites.append((number, column))
assert [reference[col].upper() for _, col in sites] == ["C", "R"]
clades = {tree.ptn_of[node]: set(tree.leaves_below(node)) for node in tree.nodes
          if tree.ptn_of[node] == "PTN000697629"}
comparison = {"C9JR72", "Q8C828", "A0A8V0Z2K6", "H9G966", "H2L4U0", "A0A8M1PS76", "X1WCK8", "H2LJG7", "A0A8M9Q942"}
for node in alignment:
    if tree.nodes[node].children:
        continue
    leaf = tree.leaf(node)
    if leaf.accession not in comparison:
        continue
    other = alignment[node]
    pairs = [(a.upper(), b.upper()) for a, b in zip(reference, other, strict=True) if a.isalpha() and b.isalpha()]
    names = [clade for clade, leaves in clades.items() if node in leaves]
    print("leaf", leaf.accession, leaf.organism, tree.subfamily_of[node], tree.ptn_of[node],
          ",".join(names) or "-", len(pairs), sum(a == b for a, b in pairs),
          *(f"{number}@{col+1}={other[col].upper()}" for number, col in sites), sep="\t")
for name, leaves in clades.items():
    print("clade", name, len(leaves), sep="\t")

family, node = release.locate_node("PTN002915601")
source_tree = release.tree(family)
leaves = source_tree.leaves_below(node)
print("clade", "PTN002915601", len(leaves), family, sep="\t")
for leaf_node in leaves:
    leaf = source_tree.leaf(leaf_node)
    print("source leaf", leaf.accession, leaf.organism, source_tree.subfamily_of[leaf_node],
          source_tree.ptn_of[leaf_node], "PTN002915601", sep="\t")
