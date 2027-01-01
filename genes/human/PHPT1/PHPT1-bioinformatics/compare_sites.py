"""Print residues aligned to the five human PHPT1 positions tested in PMID:16219293.

Run from the repository root with the pinned PANTHER 19.0 SQLite release.
"""

import csv
import sys

from ai_gene_review.etl.panther_release import PantherRelease, embed_row

family = "PTHR12258"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
sequences = release.sequences(family)
leaves = tree.leaves_below(tree.root)
human = next(n for n in leaves if tree.nodes[n].long_id.endswith("=Q9NRX4"))
human_seq = sequences[tree.nodes[human].long_id]
coordinates = embed_row(alignment[human], human_seq)
sites = (45, 53, 78, 81, 102)
columns = [coordinates.index((site, True)) for site in sites]
assert "".join(human_seq[n - 1] for n in sites) == "RHRHH"
assert set(leaves) == set(alignment)

sar_leaves = set(tree.leaves_below(tree.an_of["PTN008337673"]))
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["leaf", "sequence", "subfamily", "root_branch", "R45", "H53", "R78", "H81", "H102"])
for node in sorted(leaves, key=lambda n: tree.nodes[n].long_id):
    row = alignment[node]
    group = "SAR/HA_supergroup" if node in sar_leaves else "Unikonts"
    out.writerow([tree.ptn_of[node], tree.nodes[node].long_id, tree.subfamily_of[node],
                  group, *(row[col] for col in columns)])
