"""Report subfamilies and the alignment columns of the two human bS21m contact sites."""
from collections import Counter, defaultdict

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    release = PantherRelease()
    family = "PTHR21109"
    tree = release.tree(family)
    groups = defaultdict(list)
    nodes = {}
    for node in tree.leaves_below(tree.root):
        leaf = tree.leaf(node)
        nodes[leaf.accession] = node
        groups[tree.subfamily_of[node]].append(leaf)
    for sf, leaves in sorted(groups.items()):
        organisms = ", ".join(sorted({leaf.organism for leaf in leaves}))
        print(f"{sf} has {len(leaves)} reference leaves. Organisms: {organisms}.")
    for acc in ("P82921", "P82920", "P82024", "A0A1I9LRJ3"):
        node = nodes[acc]
        print(f"{acc} ({tree.leaf(node).organism}) is in {tree.subfamily_of[node]}.")
    aligned = release.alignment(family)
    sequences = {k.split("UniProtKB=")[-1]: v for k, v in release.sequences(family).items()}
    human = embed_row(aligned[nodes["P82921"]], sequences["P82921"])
    for pos in (47, 52):
        col = column_of_position(human, pos)
        counts = Counter(aligned[n][col] for n in tree.leaves_below(tree.root))
        residues = ", ".join(f"{aa}={count}" for aa, count in sorted(counts.items()))
        print(f"P82921 {sequences['P82921'][pos-1]}{pos}, column {col+1}, {sum(counts.values())} sequences: {residues}.")
        print(f"Spinach P82024 at human position {pos}: {aligned[nodes['P82024']][col]}.")


if __name__ == "__main__":
    main()
