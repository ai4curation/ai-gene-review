"""Map the experimentally tested E. coli TrmO motif to the PANTHER 19.0 tree alignment."""

from ai_gene_review.etl.panther_release import PantherRelease, embed_row


def main():
    family = "PTHR12818"
    release = PantherRelease()
    if release.manifest()["release"] != "19.0":
        raise ValueError("Use PANTHER release 19.0 to reproduce these coordinates")
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {node for node in tree.nodes if tree.is_leaf(node)}
    if set(alignment) != leaves:
        raise ValueError("The tree leaves and the alignment rows differ")
    width, = {len(row) for row in alignment.values()}

    anchor = tree.find_leaf("UniProtKB:P28634")
    full_sequence = release.sequences(family)[tree.nodes[anchor].long_id]
    mapping = embed_row(alignment[anchor], full_sequence)
    if mapping is None:
        raise ValueError("Cannot map the E. coli alignment row to its full sequence")
    positions = range(194, 200)
    columns = [mapping.index((pos, True)) for pos in positions]
    print(f"{family}: {len(leaves)} leaves, {width} alignment columns")
    print("E. coli residues 194–199 map to columns (one-based):", *(i + 1 for i in columns))
    print("Accession  Organism  Subfamily       Leaf   Leaf PTN      Root child    Window")
    for accession in ("P28634", "Q9BU70", "Q54CD3", "F0ZXQ8", "Q5JED3", "Q5JG53"):
        node = tree.find_leaf(f"UniProtKB:{accession}")
        organism = tree.leaf(node).organism
        root_child = tree.lineage(node)[1]
        window = "".join(alignment[node][i] for i in columns)
        print(f"{accession:9}  {organism:8}  {tree.subfamily_of[node]:14}  {node:5}  "
              f"{tree.ptn_of[node]}  {tree.ptn_of[root_child]}  {window}")


if __name__ == "__main__":
    main()
