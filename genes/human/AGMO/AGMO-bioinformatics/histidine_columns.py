"""Count the eight aligned human AGMO histidines by PANTHER subfamily."""
from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

release = PantherRelease()
family = "PTHR21624"
tree = release.tree(family)
alignment = release.alignment(family)
anchor = tree.find_leaf("UniProtKB:Q6ZNB7")
sequence = release.sequences(family)[tree.nodes[anchor].long_id]
mapping = embed_row(alignment[anchor], sequence)
positions = [132, 136, 145, 148, 149, 221, 224, 225]
columns = [column_of_position(mapping, position) for position in positions]
for position, column in zip(positions, columns):
    assert mapping[column] == (position, True) and sequence[position - 1] == "H"
print("Alignment columns (1-based)", [column + 1 for column in columns])
counts = {}
for leaf, row in alignment.items():
    subfamily = tree.subfamily_of[leaf]
    counts.setdefault(subfamily, Counter())["".join(row[col] for col in columns)] += 1
for subfamily, patterns in sorted(counts.items()):
    print(subfamily, sum(patterns.values()), dict(patterns))
