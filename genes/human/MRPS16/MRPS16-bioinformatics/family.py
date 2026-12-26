"""Map the two human bS16m sites and their homologous positions in PANTHER 19.0."""
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    family = "PTHR12919"
    release = PantherRelease()
    tree = release.tree(family)
    alignment = release.alignment(family)
    leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
    human = alignment[leaves["Q9Y3D3"]]
    sequence = next(seq for key, seq in release.sequences(family).items() if key.endswith("UniProtKB=Q9Y3D3"))
    embedded = embed_row(human, sequence)
    columns = [column_of_position(embedded, residue) for residue in (26, 39)]
    counts = Counter(tree.subfamily_of[node] for node in leaves.values())
    species = {tree.leaf(node).organism for node in leaves.values()}
    print(f"{family}: {len(leaves)} reference leaves, {len(species)} species, {len(counts)} subfamilies.")
    for subfamily, count in sorted(counts.items()):
        print(f"{subfamily}: {count} reference leaves.")
    for accession, node in sorted(leaves.items()):
        row = alignment[node]
        paired = [(a, b) for a, b in zip(human, row) if a.isalpha() and b.isalpha()]
        ident = sum(a == b for a, b in paired)
        print(accession, tree.leaf(node).organism, tree.ptn_of[node], tree.subfamily_of[node],
              f"human-aligned identities {ident}/{len(paired)}",
              f"C26 column {columns[0]+1}: {row[columns[0]]}",
              f"N39 column {columns[1]+1}: {row[columns[1]]}", sep="\t")
    for col in columns:
        print(f"Column {col+1} has {sum(alignment[i][col] == human[col] for i in leaves.values())}"
              f"/{len(leaves)} reference leaves with human residue {human[col]}.")
    paint = Path("interpro/panther") / family / f"{family}-paint.tsv"
    rows = [line.split("\t") for line in paint.read_text().splitlines()[1:]]
    count = sum(r[2] == "GO:0032543" and r[4] == "IBD" and r[5] == "false" for r in rows)
    print(f"{family} PAINT slice: {len(rows)} records; {count} positive GO:0032543 IBD gains.")


if __name__ == "__main__":
    main()
