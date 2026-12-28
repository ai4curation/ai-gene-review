# EURL sequence comparison

PANTHER 19.0 places all 25 release leaves in PTHR15961:SF3. PTN002312666 is the eumetazoan root. PTN002698566 is the Euteleostomi node and PTN000409774 is its mammalian descendant.

The release family alignment was compared with canonical human Q9NYK6, which matches its complete ungapped 297-residue leaf. The last column measures sequence conservation in the human UniProtKB predicted coiled coil (227–256). These counts do not establish the presence of a coiled coil or a binding interface in the other species.

Species | Accession | Leaf | Matches / human positions | Matches / 30 coil positions
---|---|---|---|---
HUMAN | Q9NYK6 | PTN002496803 | 297/297 | 30/30
PANTR | H2QKV4 | PTN000409781 | 296/297 | 30/30
GORGO | A0A2I2Y1K5 | PTN002698568 | 296/297 | 29/30
MACMU | F6SSP3 | PTN002698569 | 291/297 | 30/30
MOUSE | Q9D7G4 | PTN000409784 | 239/297 | 25/30
RAT | A0A8I6ARB3 | PTN000409785 | 246/297 | 25/30
BOVIN | Q32L32 | PTN000409787 | 266/297 | 26/30
PIG | A0A8D2BUT5 | PTN009028639 | 265/297 | 25/30
HORSE | A0A9L0T490 | PTN009028640 | 275/297 | 27/30
FELCA | A0A337S1J1 | PTN007655766 | 269/297 | 27/30
CANLF | A0A8I3PPV3 | PTN000409788 | 271/297 | 26/30
MONDO | A0A5F8H2Z9 | PTN000409789 | 222/297 | 24/30
ORNAN | A0A6I8N0I9 | PTN000409790 | 178/297 | 24/30
CHICK | Q9I8W6 | PTN001815076 | 219/297 | 23/30
CHICK | R4GHL8 | PTN000409791 | 219/297 | 23/30
ANOCA | A0A803TUK3 | PTN001440240 | 151/297 | 0/30
XENLA | A0A1L8HCS1 | PTN009028643 | 193/297 | 13/30
XENLA | A0A1L8H546 | PTN009028644 | 191/297 | 13/30
XENTR | A0A803JJ81 | PTN008562332 | 196/297 | 13/30
ORYLA | A0A3B3HC13 | PTN007655767 | 111/297 | 5/30
DANRE | Q503Y8 | PTN000409795 | 148/297 | 19/30
LEPOC | W5MAM4 | PTN002698572 | 162/297 | 15/30
BRAFL | A0A9J7HHX5 | PTN009028645 | 67/297 | 7/30
STRPU | A0A7M7LL35 | PTN001041654 | 67/297 | 7/30
TRIAD | B3RU93 | PTN001440242 | 42/297 | 2/30

## Reproduction

Run in the repository environment with PANTHER 19.0 installed. Every reference column counts in the denominator, including a gap in the comparison sequence.

```python
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR15961")
alignment = release.alignment("PTHR15961")
node = "AN13"
path = []
while node is not None:
    path.append((tree.ptn_of[node], tree.nodes[node].taxon))
    node = tree.nodes[node].parent
for ptn, taxon in reversed(path):
    print(ptn, taxon)
human = alignment["AN13"].upper()
columns = [i for i, residue in enumerate(human) if residue != "-"]
for node in tree.leaves_below(tree.root):
    other = alignment[node].upper()
    whole = sum(other[i] == human[i] for i in columns)
    coil = sum(other[i] == human[i] for i in columns[226:256])
    print(tree.leaf(node).accession, tree.ptn_of[node], whole, len(columns), coil)
```
