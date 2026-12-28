# ERICH2 family alignment

All 25 leaves of release 19.0 descend from PTN004545852 and belong to SF2. The human row contains 155 aligned residues, corresponding to A1L162 residues 2–156. Coverage is the number of these columns occupied in the comparison row. Identities are exact matches, with all 155 human columns in the denominator.

Organism | Accession | Node | Subfamily | Coverage | Identities
--- | --- | --- | --- | ---: | ---:
HUMAN | A1L162 | PTN002502246 | PTHR21520:SF2 | 155 | 155
PANTR | H2R6E4 | PTN000488006 | PTHR21520:SF2 | 155 | 153
GORGO | G3S5T6 | PTN002726630 | PTHR21520:SF2 | 155 | 153
MACMU | F7GM99 | PTN009047094 | PTHR21520:SF2 | 155 | 149
MOUSE | E9Q1A6 | PTN000488009 | PTHR21520:SF2 | 152 | 97
RAT | Q66H03 | PTN000488010 | PTHR21520:SF2 | 152 | 99
BOVIN | A6QQ66 | PTN000488011 | PTHR21520:SF2 | 141 | 102
PIG | A0A5G2QHR3 | PTN009047095 | PTHR21520:SF2 | 145 | 105
HORSE | F6ZGV8 | PTN009047096 | PTHR21520:SF2 | 154 | 115
FELCA | M3X5E7 | PTN001852638 | PTHR21520:SF2 | 154 | 116
CANLF | A0A8I3PRK0 | PTN009047097 | PTHR21520:SF2 | 153 | 115
MONDO | A0A5F8H9E4 | PTN001470176 | PTHR21520:SF2 | 141 | 68
XENLA | A0A8J0TUK4 | PTN009047099 | PTHR21520:SF2 | 137 | 58
XENTR | A0A6I8SJI9 | PTN008577228 | PTHR21520:SF2 | 137 | 57
DANRE | A0A8M3B054 | PTN007694726 | PTHR21520:SF2 | 149 | 56
BRAFL | A0A9J7HFL0 | PTN009047100 | PTHR21520:SF2 | 151 | 52
STRPU | A0A7M7PV09 | PTN008577229 | PTHR21520:SF2 | 155 | 52
DROME | Q9VFH8 | PTN000488012 | PTHR21520:SF2 | 155 | 35
ANOGA | F5HLY8 | PTN001088959 | PTHR21520:SF2 | 144 | 38
TRICA | D6X466 | PTN002726632 | PTHR21520:SF2 | 125 | 46
NEMVE | A7RXE3 | PTN001088961 | PTHR21520:SF2 | 108 | 25
TRIAD | B3S8S5 | PTN001088962 | PTHR21520:SF2 | 113 | 24
MONBE | A9VC00 | PTN009047101 | PTHR21520:SF2 | 111 | 25
BATDJ | F4NWT8 | PTN002726633 | PTHR21520:SF2 | 122 | 28
PHYRM | H3HDN0 | PTN004545854 | PTHR21520:SF2 | 124 | 25

Reproduce from the repository root with the PANTHER 19.0 release database.

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR21520")
alignment = release.alignment("PTHR21520")
human = alignment["AN15"].upper()
columns = [i for i, residue in enumerate(human) if residue != "-"]
print(tree.ptn_of[tree.root])
for node in tree.leaves_below(tree.root):
    other = alignment[node].upper()
    coverage = sum(other[i] != "-" for i in columns)
    identities = sum(other[i] == human[i] for i in columns)
    print(tree.leaf(node), tree.ptn_of[node], tree.subfamily_of[node], coverage, identities)
```
