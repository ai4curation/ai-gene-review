"""Compare the Swiss-Prot family cache, release-19 leaves and DAPK2 kinase columns.

From the repository root, after fetching the PANTHER release, run
uv run python interpro/panther/PTHR24342/placement.py.
"""
import csv
from collections import Counter
from functools import reduce
from pathlib import Path

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


family = "PTHR24342"
folder = Path(__file__).resolve().parent
with (folder / f"{family}-entries.csv").open() as stream:
    entries = {row["id"]: row for row in csv.DictReader(stream)}

release = PantherRelease()
for accession in ("Q32MK0", "Q3UIZ8", "E9PT87", "A8C984"):
    for native, leaf in release.locate_accession(accession):
        tree = release.tree(native)
        print(accession, entries[accession]["subfamily"], native, tree.subfamily_of[leaf], tree.ptn_of[leaf])

tree = release.tree(family)
leaves = tree.leaves_below(tree.root)
sf20 = [leaf for leaf in leaves if tree.subfamily_of[leaf] == f"{family}:SF20"]
common = reduce(tree.mrca, sf20)
print("Native SF20", tree.ptn_of[common], [tree.leaf(a).accession for a in sf20])

rows = release.alignment(family)
sequences = release.sequences(family)
anchor = tree.find_leaf("UniProtKB:Q9UIK4")
embedding = embed_row(rows[anchor], sequences[tree.nodes[anchor].long_id])
columns = [column_of_position(embedding, pos) for pos in (52, 149)]
assert all(embedding[column][1] for column in columns)
print("DAPK2 Lys52 and Asp149, columns numbered from 1:", *(column + 1 for column in columns))
for node in (tree.root, *tree.nodes[tree.root].children):
    observed = Counter()
    for leaf in tree.leaves_below(node):
        sites = "".join(rows[leaf][column] for column in columns)
        observed[sites] += 1
        if node == tree.root and sites != "KD":
            print(tree.leaf(leaf).accession, tree.subfamily_of[leaf], sites)
    print(tree.ptn_of[node], dict(sorted(observed.items())))

target_family, target = release.locate_accession("Q32MK0")[0]
target_tree = release.tree(target_family)
lineage = {target_tree.ptn_of[a] for a in target_tree.lineage(target)}
with (folder.parent / target_family / f"{target_family}-paint.tsv").open() as stream:
    losses = [row for row in csv.DictReader(stream, delimiter="\t")
              if row["node"] in lineage and row["evidence"] in ("IRD", "IKR")]
print("Archived IRD/IKR rows on the native human lineage:", len(losses))
