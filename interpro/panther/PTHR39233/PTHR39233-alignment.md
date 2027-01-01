# FNDC10 membrane-spanning segment in PANTHER 19.0

The canonical 226-residue human protein and the 216-residue release sequence differ outside the predicted helix. The unique exact match to canonical residues 183–203 starts at position 173 in the ungapped release sequence. Each row gives the aligned segment and the count of A, V, I, L, M, F, W, Y and C among its 21 columns. This comparison tests conservation of the hydrophobic stretch. It cannot identify the membrane in cells.

```text
PTN002867438 15 ['PTHR39233:SF1']
HUMAN | F2Z333 | IVVAMTAVGGSICVMLVVICL | 17
PANTR | H2RGD1 | IVVAMTAVGGSICVMLVVICL | 17
MACMU | A0A1D5Q8E5 | IVVAMTAVGGSICVMLVVICL | 17
MOUSE | A2A9Q0 | IVVAMTAVGGSICVMLVVICL | 17
RAT | D4A2Q0 | IVVAMTAVGGSICVMLVVICL | 17
BOVIN | G3MYN0 | IVVAMTAVGGSICVMLVVICL | 17
PIG | A0A8W4F683 | IVVAMTAVGGSICVMLVVICL | 17
HORSE | A0A3Q2II45 | IVVAMTAVGGSICVMLVVICL | 17
FELCA | A0A337S581 | IVVAMTAVGGSICVMLVVICL | 17
ORNAN | A0A6I8N5G6 | VVIAMTAVGGAICVMLVAICL | 18
XENLA | A0A8J0TER1 | IVIAMTAVGGSICVMLVIICL | 17
XENLA | A0A1L8FM45 | LVIAMTAVGGSICVMLVIICL | 17
XENTR | A0A803K9H8 | IVIAMTAVGGSICVMLVIICL | 17
ORYLA | A0A3B3IDY3 | IVIAMTTVGGAICVMLVIICL | 17
DANRE | A0A0R4IYG0 | IVIAMTTVGGAICVMLVIICL | 17
```

From the repository root with the release cache available:

```python
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR39233")
alignment = release.alignment(tree.family)
nodes = tree.leaves_below(tree.root)
human = next(n for n in nodes if tree.leaf(n).accession == "F2Z333")
record = Path("genes/human/FNDC10/FNDC10-uniprot.txt").read_text()
seq = "".join(record.split("\nSQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
helix = seq[182:203]
aligned = alignment[human].upper()
ungapped = aligned.replace("-", "")
assert ungapped.count(helix) == 1
start = ungapped.index(helix)
columns = [i for i, res in enumerate(aligned) if res != "-"][start:start+len(helix)]
print(tree.ptn_of[tree.root], len(nodes), sorted({tree.subfamily_of[n] for n in nodes}))
for node in nodes:
    leaf = tree.leaf(node)
    segment = "".join(alignment[node][i] for i in columns).upper()
    print(leaf.organism, leaf.accession, segment, sum(r in "AVILMFWYC" for r in segment), sep=" | ")
```
