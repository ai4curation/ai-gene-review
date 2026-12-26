"""Inspect all PTHR21244 reference leaves, aligned coverage and human RNA-contact positions."""
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR21244"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    human = alignment[leaves["Q96EL2"]]
    sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q96EL2"))
    embedded = embed_row(human, sequence)
    positions = (41,64,165)
    columns = [column_of_position(embedded, pos) for pos in positions]
    subfamilies = sorted({tree.subfamily_of[node] for node in leaves.values()})
    print(f"{family} has {len(leaves)} leaves in {len({tree.leaf(node).organism for node in leaves.values()})} species, assigned to {', '.join(subfamilies)}.")
    for acc, node in sorted(leaves.items()):
        row = alignment[node]
        paired = [(a,b) for a,b in zip(human,row) if a.isalpha() and b.isalpha()]
        residues = "".join(row[c] for c in columns)
        print(f"{acc} {tree.leaf(node).organism} {tree.ptn_of[node]} {tree.subfamily_of[node]}: "
              f"{sum(a == b for a,b in paired)}/{len(paired)} identical jointly aligned residues; sites {residues}.")
    for pos,col in zip(positions,columns):
        count = sum(alignment[node][col] == human[col] for node in leaves.values())
        print(f"Human {human[col]}{pos} maps to column {col+1}, with {count}/{len(leaves)} matching reference sequences.")


if __name__ == "__main__":
    main()
