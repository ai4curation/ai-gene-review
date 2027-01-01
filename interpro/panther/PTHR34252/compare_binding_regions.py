"""Report coverage of the two human interaction regions in the PANTHER 19.0 alignment."""
import csv
import sys
from pathlib import Path

from Bio import SeqIO
from ai_gene_review.etl.panther_release import PantherRelease

family = "PTHR34252"
release = PantherRelease()
tree = release.tree(family)
alignment = release.alignment(family)
human = tree.find_leaf("UniProtKB:Q9H6J7")
human_row = alignment[human]
canonical = str(SeqIO.read(Path("genes/human/CSTPP1/CSTPP1-uniprot.txt"), "swiss").seq)
# The PANTHER alignment omits canonical Leu281. Retain UniProt coordinates.
columns = [i for i, residue in enumerate(human_row) if residue.isalpha()]
assert "".join(human_row[i].upper() for i in columns) == canonical[:280] + canonical[281:]
positions = [i for i in range(1, len(canonical) + 1) if i != 281]

out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
out.writerow(["leaf", "accession", "subfamily", "human_region", "human_columns", "paired_columns", "identities"])
for node in tree.leaves_below(tree.root):
    leaf = tree.leaf(node)
    for start, end in [(1, 111), (112, 331)]:
        region = [col for pos, col in zip(positions, columns, strict=True) if start <= pos <= end]
        paired = [col for col in region if alignment[node][col].isalpha()]
        identities = sum(human_row[col].upper() == alignment[node][col].upper() for col in paired)
        out.writerow([leaf.organism, leaf.accession, tree.subfamily_of[node], f"{start}-{end}",
                      len(region), len(paired), identities])
