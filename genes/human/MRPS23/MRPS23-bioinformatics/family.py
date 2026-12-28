"""Count PANTHER 19.0 reference leaves and aligned residues in PTHR15925."""
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR15925"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    human = alignment[leaves["Q9Y3D9"]]
    sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q9Y3D9"))
    embedded = embed_row(human, sequence)
    print(f"{family} has {len(leaves)} leaves in {len({tree.leaf(node).organism for node in leaves.values()})} species.")
    for acc, node in sorted(leaves.items()):
        print(f"{acc} {tree.leaf(node).organism} {tree.ptn_of[node]} {tree.subfamily_of[node]}.")
    for residue in (40, 48, 50):
        col = column_of_position(embedded, residue)
        count = sum(alignment[node][col] == human[col] for node in leaves.values())
        print(f"Human {human[col]}{residue} aligns to column {col+1}, with {count}/{len(leaves)} matching reference sequences.")
    paired = [(a,b) for a,b in zip(human, alignment[leaves["Q2NL27"]]) if a.isalpha() and b.isalpha()]
    print(f"Q2NL27 and Q9Y3D9 have {sum(a == b for a,b in paired)}/{len(paired)} identical jointly aligned residues.")


if __name__ == "__main__":
    main()
