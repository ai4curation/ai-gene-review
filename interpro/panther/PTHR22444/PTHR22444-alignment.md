# PTHR22444 release alignment

All 19 PANTHER 19.0 leaves descend from PTN002731052 and belong to SF1. The reviewed UniProtKB member is human Q86X53. The [InterPro match to PF28319](https://www.ebi.ac.uk/interpro/api/entry/pfam/PF28319/protein/uniprot/Q86X53/) spans Q86X53 residues 334–437.

The release represents Q86X53 positions 1–213 and 320–443. Positions 214–319 are absent from the human alignment row. The complete 104-residue C-terminal Pfam match is represented. The final column compares the other 233 represented human positions. All identity counts are exact matches to the human sequence, with human positions as the denominator.

Species | Accession | Node | Domain coverage / 104 | Domain identities / 104 | Other identities / 233
--- | --- | --- | ---: | ---: | ---:
HUMAN | Q86X53 | PTN002503089 | 104 | 104 | 233
PANTR | H2R456 | PTN000500306 | 104 | 100 | 222
GORGO | G3R7Z3 | PTN002731054 | 104 | 102 | 226
MACMU | F6QB67 | PTN000500307 | 104 | 95 | 211
MOUSE | E9PY43 | PTN000500309 | 103 | 70 | 123
RAT | F7FM87 | PTN000500310 | 103 | 70 | 115
BOVIN | F1MGX3 | PTN007702740 | 104 | 69 | 136
PIG | A0A287BMB1 | PTN001475179 | 104 | 78 | 137
HORSE | F6TVF5 | PTN009050027 | 104 | 74 | 95
FELCA | M3VYI9 | PTN001859359 | 104 | 69 | 133
CANLF | A0A8I3P113 | PTN009050028 | 104 | 68 | 119
MONDO | A0A5F8GEZ9 | PTN000500314 | 104 | 54 | 90
CHICK | A0A8V0XA59 | PTN002731055 | 103 | 53 | 73
ANOCA | A0A803SMF8 | PTN009050029 | 104 | 45 | 77
XENLA | Q0IHJ7 | PTN009050031 | 101 | 44 | 58
XENTR | B0BM71 | PTN008579668 | 101 | 41 | 60
ORYLA | H2MS78 | PTN002731058 | 104 | 28 | 56
DANRE | E7FD79 | PTN001096030 | 101 | 33 | 57
LEPOC | W5NKZ4 | PTN002731059 | 104 | 41 | 58

Run against the repository PANTHER 19.0 database and the tracked human Swiss-Prot sequence.

```python
from Bio import SwissProt
from ai_gene_review.etl.panther_release import PantherRelease

release = PantherRelease()
tree = release.tree("PTHR22444")
alignment = release.alignment("PTHR22444")
human_node = next(n for n in tree.leaves_below(tree.root) if tree.leaf(n).accession == "Q86X53")
human = alignment[human_node].upper()
columns = [i for i, aa in enumerate(human) if aa != "-"]
ungapped = "".join(human[i] for i in columns)
with open("genes/human/ERICH1/ERICH1-uniprot.txt") as handle:
    canonical = SwissProt.read(handle).sequence
assert ungapped == canonical[:213] + canonical[319:]
start = ungapped.index(canonical[333:437])
domain = columns[start:start + 104]
other = [i for i in columns if i not in domain]
for n in tree.leaves_below(tree.root):
    s = alignment[n].upper()
    leaf = tree.leaf(n)
    print(leaf.organism, leaf.accession, tree.ptn_of[n],
          sum(s[i] != "-" for i in domain), sum(s[i] == human[i] for i in domain),
          sum(s[i] == human[i] for i in other), sep=" | ")
```
