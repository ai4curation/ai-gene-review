"""Map the human Arg59 alignment column into each PANTHER 19.0 family member."""
import csv
import sys
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

db = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
family = "PTHR15435"
tree = db.tree(family)
alignment = db.alignment(family)
sequences = {key.split("UniProtKB=")[-1]: seq for key, seq in db.sequences(family).items()}
_, anchor = db.locate_accession("Q9Y664")[0]
column = column_of_position(embed_row(alignment[anchor], sequences["Q9Y664"]), 59)
if alignment[anchor][column] != "R":
    raise ValueError("Anchor does not align to Arg59")
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["accession", "organism", "subfamily", "tree_leaf", "alignment_column", "amino_acid", "sequence_position", "next_residue"])
for node in sorted(alignment):
    if tree.nodes[node].children:
        continue
    member = tree.leaf(node)
    seq = sequences[member.accession]
    mapped = embed_row(alignment[node], seq)
    pos = mapped[column][0] if mapped and alignment[node][column].isalpha() and mapped[column][1] else None
    writer.writerow([member.accession, member.organism, tree.subfamily_of[node], tree.ptn_of[node], column + 1,
                     alignment[node][column], pos or ".", seq[pos:pos+1] if pos else "."])
