# PTHR34094 release alignment

PANTHER 19.0 tree and alignment. Counts refer to the 367 non-gap columns of the human release sequence. They are not residue numbers in the 392-residue canonical protein.

Leaf count and root event, followed by organism, accession, identities, occupied columns and human columns.

33 HORIZONTAL_TRANSFER
PTN005037194 | PTHR34094:SF1 | 33 of 33 leaves
LISMO | Q8Y9D1 | 50 | 285 | 367
HUMAN | Q8N0U4 | 367 | 367 | 367
MOUSE | Q7TPD2 | 265 | 362 | 367
DANRE | E7FCG2 | 134 | 366 | 367
DROME | Q7K1W5 | 72 | 348 | 367

Run from the repository root with the release cache.

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR34094")
alignment = release.alignment("PTHR34094")
leaves = tree.leaves_below(tree.root)
human = next(node for node in leaves if tree.leaf(node).accession == "Q8N0U4")
reference = alignment[human].upper()
positions = [i for i, residue in enumerate(reference) if residue != "-"]
print(len(leaves), tree.nodes[tree.root].event)
sf = tree.subfamily_of[tree.root]
count = sum(tree.subfamily_of[node] == sf for node in leaves)
print(f"{tree.ptn_of[tree.root]} | {sf} | {count} of {len(leaves)} leaves")
for node in leaves:
    leaf = tree.leaf(node)
    if leaf.organism in {"HUMAN", "MOUSE", "DANRE", "DROME", "LISMO"}:
        seq = alignment[node].upper()
        identical = sum(seq[i] == reference[i] for i in positions)
        occupied = sum(seq[i] != "-" for i in positions)
        print(leaf.organism, leaf.accession, identical, occupied, len(positions), sep=" | ")
```
