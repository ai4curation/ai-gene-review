"""Report NRAC orthology and duplication in the PANTHER 19 release."""
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR36868"
release = PantherRelease()
tree = release.tree(family)
leaves = tree.leaves_below(tree.root)
print("# NRAC placements in PANTHER 19.0\n")
print("Run `placements.py` from the repository root with the PANTHER release database available.\n")
print(f"The {tree.nodes[tree.root].taxon} root {tree.ptn_of[tree.root]} contains "
      f"{len(leaves)} leaves in {len({tree.leaf(n).organism for n in leaves})} species.")
for subfamily, count in Counter(tree.subfamily_of[n] for n in leaves).items():
    print(f"{subfamily} contains {count} leaves.")
human = next(n for n in leaves if tree.leaf(n).accession == "Q8N912")
for node in leaves:
    leaf = tree.leaf(node)
    if leaf.organism in ("MOUSE", "BOVIN"):
        ancestor = tree.mrca(node, human)
        print(f"\n{leaf.organism} {leaf.accession} and human Q8N912 meet at "
              f"{tree.ptn_of[ancestor]} ({tree.nodes[ancestor].taxon}, {tree.nodes[ancestor].event}).")
for node, record in tree.nodes.items():
    if record.event == "DUPLICATION":
        proteins = ", ".join(tree.leaf(n).accession for n in tree.leaves_below(node))
        print(f"\nDuplication {tree.ptn_of[node]} subtends {proteins}.")
