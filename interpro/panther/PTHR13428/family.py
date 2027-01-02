"""Print release placements and residue comparisons for the MAN1 family.

Run from the repository root with the PANTHER 19.0 SQLite release installed.
UniProt provides the canonical protein sequences and current family assignments.
"""
import csv
import sys
from collections import Counter
from pathlib import Path

import requests
from Bio.Align import PairwiseAligner, substitution_matrices
from ai_gene_review.etl.panther_release import PantherRelease


release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
tree = release.tree("PTHR13428")
leaves = [n for n in tree.nodes if not tree.nodes[n].children]
for subfamily, count in sorted(Counter(tree.subfamily_of[n] for n in leaves).items()):
    writer.writerow(["release_subfamily", subfamily, count])
for node in ("PTN005357033", "PTN000755902", "PTN001412150", "PTN000334938"):
    family, ancestor = release.locate_node(node)
    tree = release.tree(family)
    descendants = tree.leaves_below(ancestor)
    writer.writerow(["node", node, family, len(descendants)])
    selected = {"Q8NC56", "Q9Y2U8", "Q54C61", "F4KHI7", "Q54QQ7", "O13845",
                "Q9N368", "A8XIX5", "A0A2A6BYD3", "Q9WU40", "Q6DVA0", "Q10109", "O13712"}
    for leaf in sorted(descendants, key=lambda n: tree.leaf(n).accession):
        protein = tree.leaf(leaf)
        if protein.accession in selected:
            writer.writerow(["leaf", node, tree.ptn_of[leaf], protein.accession,
                             protein.organism, tree.subfamily_of[leaf]])

accessions = ["Q9Y2U8", "Q9WU40", "A0A8V0YHI1", "Q5TZH9", "Q7JRE4",
              "Q8NC56", "Q9XTB5", "Q6DVA0", "Q9N368", "A8XIX5", "A0A2A6BYD3"]
sequences = {}
for accession in accessions:
    response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=45)
    response.raise_for_status()
    entry = response.json()
    classification = [r["id"] for r in entry["uniProtKBCrossReferences"] if r["database"] == "PANTHER"]
    writer.writerow(["current", accession, entry["primaryAccession"], ",".join(sorted(classification))])
    sequences[accession] = entry["sequence"]["value"]

aligner = PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                          open_gap_score=-10, extend_gap_score=-0.5)
positions = [765, 766, 835, 836, 855, 860]
human = sequences["Q9Y2U8"][740:905]
for accession in accessions[1:5]:
    target = sequences[accession]
    alignment = aligner.align(human, target)[0]
    pairs = {i: j for i, j in alignment.indices.T if i >= 0 and j >= 0}
    sites = ",".join(f"{human[p-741]}{p}={target[pairs[p-741]] if p-741 in pairs else '-'}"
                     for p in positions)
    writer.writerow(["interface", accession, sites, len(pairs),
                     sum(human[i] == target[j] for i, j in pairs.items())])

family = "PTHR13428"
tree = release.tree(family)
proteins = {name.rsplit("UniProtKB=", 1)[-1]: sequence.replace("-", "").replace(".", "")
            for name, sequence in release.sequences(family).items()}
for leaf in sorted(leaves, key=lambda n: tree.leaf(n).accession):
    if tree.subfamily_of[leaf] != family + ":SF10":
        continue
    accession = tree.leaf(leaf).accession
    target = proteins[accession]
    alignment = aligner.align(human, target)[0]
    pairs = {i: j for i, j in alignment.indices.T if i >= 0 and j >= 0}
    retained = "".join(target[pairs[p-741]] if p-741 in pairs else "-" for p in positions)
    writer.writerow(["release_interface", accession, retained, len(pairs)])
