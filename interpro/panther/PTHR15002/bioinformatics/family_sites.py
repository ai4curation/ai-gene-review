"""Map the published S. cerevisiae Las1 active site to the PANTHER 19 alignment.

Run from the repository root with the release SQLite in .cache/panther_release.
The release alignment omits insertions, so use a unique flanking sequence in
both UniProt and the aligned reference instead of treating positions as columns.
"""
from collections import Counter
from pathlib import Path

import requests
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease(Path(".cache/panther_release/PANTHER19.0.sqlite"))
tree = release.tree("PTHR15002")
alignment = release.alignment("PTHR15002")
accession = "P36146"
response = requests.get(f"https://rest.uniprot.org/uniprotkb/{accession}.json", timeout=30)
response.raise_for_status()
sequence = response.json()["sequence"]["value"]
positions = (129, 130, 134)
assert "".join(sequence[p - 1] for p in positions) == "RHH"
start, stop = 124, 135
anchor = sequence[start - 1:stop]
key = next(k for k, n in tree.nodes.items() if n.long_id.endswith("=" + accession))
reference = alignment[key]
assert sequence.count(anchor) == reference.count(anchor) == 1
columns = [reference.index(anchor) + pos - start for pos in positions]
print(f"{accession} residues 129,130,134 ({anchor}) map to release columns " +
      ",".join(str(i + 1) for i in columns) + " (one-based).")
for child in tree.nodes[tree.root].children:
    counts = Counter()
    exceptions = []
    for leaf in tree.leaves_below(child):
        protein = tree.nodes[leaf]
        residues = "".join(alignment[leaf][i] for i in columns)
        counts[residues] += 1
        if residues != "RHH":
            exceptions.append(protein.long_id + " aligned residues=" + residues.replace("-", "[gap]") + ".")
    print(tree.nodes[child].taxon, " ".join(f"{k}={v}" for k,v in sorted(counts.items())), sep="\t")
    for item in exceptions:
        print("Variant\t" + item)
