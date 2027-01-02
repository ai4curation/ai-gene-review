"""Summarize relevant PTHR21676 placements in the local PANTHER 19 release."""
from collections import Counter
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

family = "PTHR21676"
release = PantherRelease(DEFAULT_DB)
tree = release.tree(family)
human = next(node for fam, node in release.locate_accession("Q69YW2") if fam == family)
paint = tree.an_of["PTN002729201"]

print("# STUM orthology in PANTHER 19.0\n")
print("Run `assess_tree.py` from the repository root after `just fetch-panther-release`.\n")
for accession in ("Q69YW2", "Q0VBF8", "Q5TYP8", "Q9W2E1", "P16537", "Q965S1"):
    node = next(node for fam, node in release.locate_accession(accession) if fam == family)
    print(f"{accession} ({tree.leaf(node).organism}) is {tree.ptn_of[node]} in {tree.subfamily_of[node]}.")
    if node != human:
        ancestor = tree.mrca(human, node)
        print(f"{accession} and human Q69YW2 meet at {tree.ptn_of[ancestor]} "
              f"({tree.nodes[ancestor].event}, {tree.nodes[ancestor].taxon}).")
    print()
print(f"The family root {tree.ptn_of[tree.root]} is assigned to {tree.nodes[tree.root].taxon}.")
for subfamily, count in sorted(Counter(tree.subfamily_of[n] for n in tree.leaves_below(tree.root)).items()):
    print(f"{subfamily} contains {count} release leaves.")
print()
for child in tree.nodes[paint].children:
    species = sorted({tree.leaf(n).organism for n in tree.leaves_below(child)})
    print(f"Child {tree.ptn_of[child]} of PTN002729201 contains {', '.join(species)}.")
