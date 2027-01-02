"""Report PANTHER 19.0 residues at human G0S2 positions studied by mutagenesis.

From the repository root run uv run python interpro/panther/PTHR15570/PTHR15570-sites.py.
"""
import csv
import sys

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

release = PantherRelease(DEFAULT_DB)
family = "PTHR15570"
tree = release.tree(family)
alignment = release.alignment(family)
human = next(key for key in alignment if "UniProtKB=P27469" in tree.nodes[key].long_id)
columns = [index for index, residue in enumerate(alignment[human]) if residue != "-"]
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
writer.writerow(["leaf", "human_27_42", "human_39_42"])
for key, row in sorted(alignment.items(), key=lambda entry: tree.nodes[entry[0]].long_id):
    region = "".join(row[i] for i in columns[26:42])
    writer.writerow([tree.nodes[key].long_id, region, region[-4:]])
