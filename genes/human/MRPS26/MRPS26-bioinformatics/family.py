"""Map three human mS26 contacts to PTHR21035 reference leaves in PANTHER 19.0."""
from collections import Counter
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR21035"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    human = alignment[leaves["Q9BYN8"]]
    sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q9BYN8"))
    embedded = embed_row(human, sequence)
    positions = (27, 28, 38)
    columns = [column_of_position(embedded, pos) for pos in positions]
    counts = Counter(tree.subfamily_of[node] for node in leaves.values())
    species = {tree.leaf(node).organism for node in leaves.values()}
    print(f"{family}: {len(leaves)} reference leaves, {len(species)} species, subfamilies {len(counts)}.")
    for subfamily, size in sorted(counts.items()):
        print(f"{subfamily}: {size} reference leaves.")
    for pos, col in zip(positions, columns):
        counts = Counter(alignment[node][col] for node in leaves.values())
        print(f"Human {sequence[pos-1]}{pos}, column {col+1}: " + ", ".join(f"{res}={n}" for res, n in sorted(counts.items())) + ".")
    for accession, node in sorted(leaves.items()):
        row = alignment[node]
        comparable = [(x, y) for x, y in zip(human, row) if x.isalpha() and y.isalpha()]
        identical = sum(x == y for x, y in comparable)
        sites = []
        for pos, col in zip(positions, columns):
            state = "gap" if row[col] == "-" else row[col]
            sites.append(f"{sequence[pos-1]}{pos} column {col+1}: {state}")
        print(accession, tree.leaf(node).organism, tree.ptn_of[node], tree.subfamily_of[node],
              f"human-aligned identities {identical}/{len(comparable)}", *sites, sep="\t")


if __name__ == "__main__":
    main()
