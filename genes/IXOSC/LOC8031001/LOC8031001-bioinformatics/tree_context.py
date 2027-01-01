"""Report the TreeGrafter node and the reference-tree leaves used to review midasin."""

from ai_gene_review.etl.panther_release import PantherRelease

FAMILY = "PTHR48103"
SOURCE_NODE = "PTN009229015"
ACCESSIONS = ["A0ACM8F9X5", "Q9NU22", "Q12019", "A8DYB0", "O94248"]


def main():
    tree = PantherRelease().tree(FAMILY)
    if tree is None or SOURCE_NODE not in tree.an_of:
        raise SystemExit(f"Missing {FAMILY} or {SOURCE_NODE} in the PANTHER release")
    print("identifier\tnode\tevent\ttaxon_or_species\treference_leaves")
    node = tree.an_of[SOURCE_NODE]
    record = tree.nodes[node]
    print(SOURCE_NODE, node, record.event, record.taxon, len(tree.leaves_below(node)), sep="\t")
    for accession in ACCESSIONS:
        leaf = tree.find_leaf(f"UniProtKB:{accession}")
        if leaf is None:
            print(accession, "-", "absent_from_tree", "-", "0", sep="\t")
        else:
            print(accession, tree.ptn_of[leaf], "LEAF", tree.leaf(leaf).organism, "1", sep="\t")


if __name__ == "__main__":
    main()
