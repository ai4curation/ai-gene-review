"""Summarize PTHR17503 and the two experimental donors in the release tree."""
from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease


def summarize():
    tree = PantherRelease().tree("PTHR17503")
    leaves = tree.leaves_below(tree.root)
    by_accession = {tree.leaf(node).accession: node for node in leaves}
    human = by_accession["Q0VAF6"]
    print("# Syncollin in the PANTHER 19.0 tree\n")
    print("Run placements.py from the repository root with the PANTHER 19.0 release database.\n")
    species = {tree.leaf(node).organism for node in leaves}
    print(f"The {tree.nodes[tree.root].taxon} root {tree.ptn_of[tree.root]} "
          f"contains {len(leaves)} leaves from {len(species)} species.\n")
    for subfamily, count in sorted(Counter(tree.subfamily_of[node] for node in leaves).items()):
        organisms = sorted({tree.leaf(node).organism for node in leaves
                            if tree.subfamily_of[node] == subfamily})
        print(f"{subfamily} contains {count} leaves from {', '.join(organisms)}.\n")
    for accession in ("O35775", "Q8VCK7"):
        if accession == "Q8VCK7":
            print()
        donor = by_accession[accession]
        ancestor = tree.mrca(human, donor)
        paths = tree.path(ancestor, human) + tree.path(ancestor, donor)
        duplications = sum(tree.nodes[node].event == "DUPLICATION" for node in paths)
        print(f"Human Q0VAF6 and {tree.leaf(donor).organism} {accession} meet at "
              f"{tree.ptn_of[ancestor]} ({tree.nodes[ancestor].taxon}, {tree.nodes[ancestor].event}), "
              f"with {duplications} duplications on their paths.")


if __name__ == "__main__":
    summarize()
