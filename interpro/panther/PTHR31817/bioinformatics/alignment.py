"""Compare the four human MATCAP1 catalytic-site columns in animal and Paramecium members of PANTHER 19.0."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease, embed_row

family = "PTHR31817"
release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree(family)
alignment = release.alignment(family)
sequences = {name.split("UniProtKB=")[-1]: seq for name, seq in release.sequences(family).items()}
leaves = {tree.leaf(node).accession: node for node in tree.leaves_below(tree.root)}
anchor = "Q68EN5"
reference = embed_row(alignment[leaves[anchor]], sequences[anchor])
positions = (280, 281, 285, 316)
columns = [reference.index((pos, True)) for pos in positions]
expected = "".join(sequences[anchor][pos-1] for pos in positions)
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["kind", "subfamily", "accession", "organism", "sites", "positions", "result"])
organisms = set(
    "ANOCA BOVIN BRAFL CANLF CHICK CIOIN DANRE FELCA GORGO HORSE HUMAN LEPOC MACMU "
    "MONDO MOUSE NEMVE ORNAN ORYLA PANTR PARTE PIG RAT STRPU XENLA XENTR".split()
)
groups = defaultdict(list)
for acc, node in sorted(leaves.items()):
    if tree.leaf(node).organism not in organisms:
        continue
    seq = sequences[acc]
    ref = embed_row(alignment[node], seq)
    sites = [ref[col] if ref else (0, False) for col in columns]
    residues = "".join(seq[pos-1] if pos and certain else "?" for pos, certain in sites)
    outcome = "unresolved" if "?" in residues else ("conserved" if residues == expected else "substituted")
    sf = tree.subfamily_of[node]
    groups[sf].append(outcome)
    writer.writerow(["member", sf, acc, tree.leaf(node).organism, residues, ",".join(str(pos) if certain and pos else "?" for pos,certain in sites), outcome])
for sf, group in sorted(groups.items()):
    counts = ", ".join(f"{label}={group.count(label)}" for label in ("conserved", "substituted", "unresolved"))
    writer.writerow(["subfamily", sf, "", "", expected, len(group), counts])
