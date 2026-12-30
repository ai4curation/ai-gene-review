"""Reproduce PTHR28641-tree-check.txt on stdout using the pinned PANTHER release."""
from collections import Counter

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position


def main():
    release = PantherRelease()
    family = "PTHR28641"
    tree = release.tree(family)
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    anchor = tree.an_of["PTN002524028"]
    columns = [column_of_position(alignment.embedding(anchor), pos) for pos in (329, 423)]

    def pair(leaf):
        return "".join(alignment.rows[leaf][col] for col in columns)

    print("PANTHER 19.0 release, family PTHR28641. Full leaf sequences and family alignment; human UniProt O95822 version 3.")
    print(f"Human positions S329 and H423 map unambiguously to alignment columns {columns[0]+1} and {columns[1]+1} (one-based).")
    for node in ("PTN004737395", "PTN002008858"):
        leaves = tree.leaves_below(tree.an_of[node])
        counts = Counter(pair(leaf) for leaf in leaves)
        others = ", ".join(f"{key} ({n})" for key, n in sorted(counts.items()) if key != "SH")
        print(f"{node}: {counts['SH']} of {len(leaves)} leaves carry Ser and His at both aligned sites. Other aligned states: {others}. A gap is uninformative about activity.")
    for node in ("PTN002008857", "PTN002524028", "PTN002008895", "PTN002008894", "PTN002008933", "PTN002008942"):
        leaf = tree.an_of[node]
        print(f"{node} {tree.nodes[leaf].long_id}: aligned pair {pair(leaf)}, terminal tripeptide {alignment.sequence(leaf)[-3:]}.")


if __name__ == "__main__":
    main()
