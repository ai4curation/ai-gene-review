"""Report PANTHER 19.0 family membership, PAINT placements and aligned human domain windows."""
import csv
from collections import defaultdict
from pathlib import Path
import sys
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

family = "PTHR14360"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
alignment = release.alignment(family)
sequences = {name.split("UniProtKB=")[-1]: seq for name, seq in release.sequences(family).items()}
nodes = {tree.leaf(n).accession: n for n in tree.leaves_below(tree.root)}
branch = set(tree.leaves_below(tree.an_of["PTN002682949"]))
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
groups = defaultdict(list)
for accession, node in sorted(nodes.items()):
    leaf = tree.leaf(node)
    sf = tree.subfamily_of[node]
    groups[sf].append(accession)
    out.writerow(["leaf", accession, leaf.organism, sf, tree.ptn_of[node],
                  "inside PTN002682949" if node in branch else "outside PTN002682949"])
for sf, accessions in sorted(groups.items()):
    out.writerow(["group", sf, len(accessions), ",".join(accessions) if len(accessions) <= 10 else "see leaf rows"])
for anchor, targets, windows in [
    ("Q96AQ8", ["F1Q729", "A0A8V0XVY6"], [(160,230), (339,358)]),
    ("Q9GZT6", ["F1QGC9", "A0A2I3SZR5", "A0A2I2Z747"], [(43,125), (231,253)]),
]:
    ref = embed_row(alignment[nodes[anchor]], sequences[anchor])
    for accession in targets:
        other = embed_row(alignment[nodes[accession]], sequences[accession])
        for start, end in windows:
            columns = [i for i,p in enumerate(ref) if p and start <= p[0] <= end]
            paired = [i for i in columns if ref[i][1] and other[i] and other[i][1]]
            identical = sum(sequences[anchor][ref[i][0]-1] == sequences[accession][other[i][0]-1] for i in paired)
            out.writerow(["alignment", anchor, f"{start}-{end}", accession, "length", len(sequences[accession]),
                          "columns", len(columns), "paired", len(paired), "identical", identical])
