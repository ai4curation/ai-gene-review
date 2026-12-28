"""Print PTHR31573 metal-ligand columns in PANTHER release 19.0 (TSV)."""
import csv
import sys
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

release = PantherRelease()
family = "PTHR31573"
tree = release.tree(family)
alignment = release.alignment(family)
anchor = tree.find_leaf("UniProtKB:Q6NS38")
sequence = release.sequences(family)[tree.nodes[anchor].long_id]
mapping = embed_row(alignment[anchor], sequence)
positions = [171, 173, 236]
columns = [column_of_position(mapping, position) for position in positions]
assert all(mapping[col] == (position, True) for col, position in zip(columns, positions))
assert "".join(sequence[pos - 1] for pos in positions) == "HDH"
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["subfamily", "organism", "accession", *(f"{sequence[pos-1]}{pos}_col{col+1}" for pos, col in zip(positions, columns))])
for node in sorted(alignment, key=lambda node: tree.leaf(node).accession):
    leaf = tree.leaf(node)
    writer.writerow([tree.subfamily_of[node], leaf.organism, leaf.accession, *(alignment[node][col] for col in columns)])
