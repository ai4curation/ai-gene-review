"""Read the GT32 DxD motif off the PANTHER alignment for every PTHR32385 leaf.

Usage: uv run python issues/go-annotation/6753/analysis/dxd_motif.py > .../dxd_motif.tsv
Needs .cache/panther_release (just fetch-panther-release). The motif columns are anchored
on the GGxYxDxD block found in imt1 (O14084). Residue numbers are in each protein's own
sequence; "?" marks a residue whose position the alignment row does not determine.
"""
import re

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR32385"
ANCHOR = "UniProtKB:O14084"
SEED_CLADE = "PTN002529441"

release = PantherRelease()
tree = release.tree(FAMILY)
assert tree is not None, f"{FAMILY} not in the release database"
rows = release.alignment(FAMILY)
seqs = release.sequences(FAMILY)


def full_sequence(an: str) -> str:
    return seqs[tree.nodes[an].long_id]


anchor = tree.find_leaf(ANCHOR)
assert anchor is not None
blocks = list(re.finditer(r"GG.Y.D.D", full_sequence(anchor)))
assert len(blocks) == 1, f"expected one GGxYxDxD block in the anchor, found {len(blocks)}"
start = blocks[0].start() + 1
anchor_embedding = embed_row(rows[anchor], full_sequence(anchor))
assert anchor_embedding is not None
columns = []
for offset in range(8):
    column = column_of_position(anchor_embedding, start + offset)
    assert column is not None, f"anchor residue {start + offset} is not aligned"
    columns.append(column)

seed_clade = tree.an_of[SEED_CLADE]
print("in_seed_clade\tleaf\taccession\torganism\tsubfamily\tblock\tfirst_D_column_residue\tsecond_D_column_residue\tDxD")
for an in tree.leaves_below(tree.root):
    leaf = tree.leaf(an)
    row = rows[an]
    block = "".join(row[c] for c in columns).upper()
    embedding = embed_row(row, full_sequence(an))
    labels = []
    for column in (columns[5], columns[7]):
        if embedding is None or row[column] == "-":
            labels.append(row[column])
            continue
        position, certain = embedding[column]
        labels.append(f"{row[column].upper()}{position}{'' if certain else '?'}")
    print(
        tree.is_ancestor(seed_clade, an), tree.ptn_of[an], leaf.accession, leaf.organism,
        tree.subfamily_of[an], block, *labels, block[5] == "D" and block[7] == "D", sep="\t",
    )
