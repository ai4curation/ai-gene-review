"""Report the homologues of the rice metal-site residues in PANTHER 19.0 SF93.

Run from the repository root with the shared PANTHER release database present.
"""
from collections import defaultdict
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position

family = "PTHR10509"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
alignment = FamilyAlignment(tree, release.alignment(family), release.sequences(family))
# Canonical numbering from the rice UniProt FT BINDING and FT MUTAGEN entries
# transcribed in COMTD1-source-observations.md.
rice_columns = {}
for accession, positions in {"Q7F8T6": (208, 234, 235), "Q9XGP7": (168, 194, 195)}.items():
    leaf = tree.find_leaf(f"UniProtKB:{accession}")
    embedding = alignment.embedding(leaf)
    columns = [column_of_position(embedding, p) for p in positions]
    assert all(c is not None and embedding[c][1] for c in columns)
    assert "".join(alignment.rows[leaf][c] for c in columns) == "DDN"
    rice_columns[accession] = columns
    print(accession, positions, "one-based alignment columns", [c + 1 for c in columns])

columns = rice_columns["Q7F8T6"]
assert columns == rice_columns["Q9XGP7"]
human = tree.find_leaf("UniProtKB:Q86VU5")
embedding = alignment.embedding(human)
assert all(embedding[c][1] for c in columns)
print("Q86VU5", [f"{alignment.rows[human][c]}{embedding[c][0]}" for c in columns])
members_by_pattern = defaultdict(list)
for leaf in tree.leaves_below(tree.root):
    if tree.subfamily_of[leaf] == tree.subfamily_of[human]:
        member = tree.leaf(leaf)
        pattern = "".join(alignment.rows[leaf][c] for c in columns)
        members_by_pattern[pattern].append(f"{member.organism}:{member.accession}")
for pattern, members in sorted(members_by_pattern.items()):
    print(pattern, len(members), " ".join(sorted(members)), sep="\t")
