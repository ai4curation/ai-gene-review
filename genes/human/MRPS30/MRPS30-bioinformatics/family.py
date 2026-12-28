"""Map three human mL65 contacts to PTHR13014 reference leaves in PANTHER 19.0."""
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR13014"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    human = alignment[leaves["Q9NP92"]]
    sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q9NP92"))
    embedded = embed_row(human, sequence)
    positions = (65, 221, 277)
    columns = [column_of_position(embedded, pos) for pos in positions]
    counts = Counter(tree.subfamily_of[node] for node in leaves.values())
    species = {tree.leaf(node).organism for node in leaves.values()}
    print(f"{family}: {len(leaves)} reference leaves, {len(species)} species, {len(counts)} subfamilies.")
    for subfamily, size in sorted(counts.items()):
        print(f"{subfamily}: {size} reference leaves.")
    for pos, col in zip(positions, columns):
        residue = sequence[pos - 1]
        matches = sum(alignment[node][col] == residue for node in leaves.values())
        print(f"{residue}{pos} column {col + 1}: {matches}/{len(leaves)} retain {residue}.")
    for accession, node in sorted(leaves.items()):
        row = alignment[node]
        comparable = [(x, y) for x, y in zip(human, row) if x.isalpha() and y.isalpha()]
        identical = sum(x == y for x, y in comparable)
        sites = [f"{sequence[pos-1]}{pos} column {col+1}: {row[col]}" for pos, col in zip(positions, columns)]
        print(accession, tree.leaf(node).organism, tree.ptn_of[node], tree.subfamily_of[node],
              f"human-aligned identities {identical}/{len(comparable)}", *sites, sep="\t")


if __name__ == "__main__":
    main()
