"""Print the PTHR31921 linker alignment from the PANTHER release database."""

from collections import Counter

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease


def main():
    release = PantherRelease()
    family = "PTHR31921"
    tree = release.tree(family)
    leaves = tree.leaves_below(tree.root)
    human, = [node for node in leaves if tree.leaf(node).accession == "Q9BVM2"]
    alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
    embedding = alignment.embedding(human)
    if embedding is None:
        raise ValueError("The human alignment row could not be mapped to its full sequence.")
    positions = range(133, 141)
    columns = [embedding.index((position, True)) for position in positions]
    motifs = {node: "".join(alignment.rows[node][i] for i in columns) for node in leaves}
    if motifs[human] != "NKKYYKKF":
        raise ValueError("The mapped anchor does not match the human linker.")
    counts = Counter(motifs.values())
    number = len(leaves)
    conserved = sum(motif[2:4] == "KY" for motif in motifs.values())
    chytrid, = [node for node in leaves if tree.leaf(node).organism == "BATDJ"]

    print("# DPCD linker conservation")
    print()
    print(f"PANTHER {release.manifest()['release']}, {family}. Human Q9BVM2 positions 133–140 "
          f"map to one-based model columns {', '.join(str(c + 1) for c in columns)}.")
    print()
    print(f"The exact human linker occurs in {counts[motifs[human]]} of {number} leaves.")
    print(f"{conserved} of {number} leaves retain human Lys135 and Tyr136.")
    print(f"The BATDJ linker is {motifs[chytrid]}.")
    print()
    print("| Organism code | UniProt accession | PAINT leaf | Linker |")
    print("|---|---|---|---|")
    for node in leaves:
        leaf = tree.leaf(node)
        print(f"| {leaf.organism} | {leaf.accession} | {tree.ptn_of[node]} | {motifs[node]} |")


if __name__ == "__main__":
    main()
