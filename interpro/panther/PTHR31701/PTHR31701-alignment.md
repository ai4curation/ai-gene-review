# ERMARD family sequence comparison

PANTHER 19.0 SF2 contains all 29 family-tree leaves. Its aligned human sequence AN16 matches positions 1–664 of the 678-residue canonical UniProt sequence Q5T6L9. The final 14 residues have no human alignment columns.

Each denominator counts human residue columns, including a gap opposite a human residue. The two windows are the predicted human transmembrane segments. The comparison measures conservation and does not predict the destination of any homolog.

Organism | Accession | Tree leaf | All human columns | Human 390–410 | Human 587–607 | Sequence opposite human 587–607
---|---|---|---|---|---|---
HUMAN | Q5T6L9 | PTN002527601 | 664/664 | 21/21 | 21/21 | VLSLILLLIALELVNIHAVCG
PANTR | H2QU25 | PTN001271623 | 652/664 | 20/21 | 20/21 | VLSLILLLIVLELVNIHAVCG
GORGO | A0A2I2Z2J5 | PTN002837654 | 645/664 | 20/21 | 21/21 | VLSLILLLIALELVNIHAVCG
MACMU | F7ALG6 | PTN001271626 | 627/664 | 18/21 | 18/21 | VLSLILFLITLELVNVHAVCG
MOUSE | F6UWZ4 | PTN007907869 | 303/664 | 12/21 | 0/21 | ---------------------
MOUSE | Q8C5D3 | PTN007907870 | 302/664 | 12/21 | 0/21 | ---------------------
MOUSE | E9Q048 | PTN001271628 | 437/664 | 12/21 | 14/21 | MLSLILLLLALELASVHAVRD
RAT | Q3B8R1 | PTN002061962 | 475/664 | 12/21 | 17/21 | VLSLILLLLALELVSVHAVHG
BOVIN | E1BEW0 | PTN007907871 | 488/664 | 15/21 | 16/21 | MLYLILLLIALELINIHMVLG
PIG | A0A287A5Z3 | PTN001588481 | 454/664 | 17/21 | 17/21 | MLYLILLLIALELVNIHLVHG
HORSE | A0A3Q2HL44 | PTN001588482 | 533/664 | 18/21 | 15/21 | VLYLILLLIAVEMVNIHELPG
FELCA | A0A337SEX7 | PTN002061960 | 504/664 | 16/21 | 18/21 | VLYLILLLIALELVNIHVVHG
CANLF | A0A8I3PIV6 | PTN001271632 | 497/664 | 14/21 | 20/21 | VLYLILLLIALELVNIHAVCG
MONDO | F7BWA4 | PTN001271633 | 433/664 | 14/21 | 13/21 | VLQLLLLLITMELVSIHIVNE
ORNAN | A0A6I8P167 | PTN008422875 | 422/664 | 15/21 | 16/21 | VLLLILLLISLELVNVHGVCE
CHICK | A0A8V0XHH2 | PTN001271635 | 386/664 | 8/21 | 15/21 | VLQLILVLITLELVNVHLVCK
ANOCA | G1KB51 | PTN001588485 | 370/664 | 8/21 | 12/21 | VLQVILILITLELISIYTVCE
XENLA | A0A1L8G235 | PTN009126212 | 323/664 | 7/21 | 6/21 | ILRLFVMLVIVNMQNIHTILE
XENTR | A0A8J0SLY9 | PTN008638190 | 324/664 | 7/21 | 6/21 | ILRLFVMLVIVNLQNVHTIPQ
BRAFL | A0A9J7LY11 | PTN009126213 | 229/664 | 3/21 | 3/21 | GLQLVVMVTVHHLLTLGDQGQ
STRPU | A0A7M7T5H2 | PTN008638191 | 178/664 | 0/21 | 0/21 | ---------------------
HELRO | T1EZI5 | PTN008638192 | 87/664 | 1/21 | 1/21 | YKWSEVVII------------
TRIAD | B3S692 | PTN001271640 | 153/664 | 2/21 | 3/21 | YVCVILLYV----STEWNQLN
MONBE | A9UZU9 | PTN001588491 | 123/664 | 1/21 | 4/21 | VIELGALLLTTPIAGRLFPVA
ENTH1 | C4M7F1 | PTN001588493 | 76/664 | 3/21 | 0/21 | ---------------------
DICDI | Q55C59 | PTN002420997 | 133/664 | 3/21 | 5/21 | -LNSFLILIKYFINNNNNNNN
DICPU | F0ZIS4 | PTN001271641 | 119/664 | 7/21 | 0/21 | ---------------------
TRIV3 | A2DYB4 | PTN001588495 | 80/664 | 2/21 | 0/21 | ---------------------
PHYRM | H3GRF5 | PTN002837657 | 112/664 | 6/21 | 4/21 | VFERMQLVSLVHLHDVAAEMA

## Reproduction

Run with the repository Python environment and PANTHER 19.0.

```python
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease
r=PantherRelease()
t=r.tree('PTHR31701'); a=r.alignment('PTHR31701')
h=a['AN16'].upper(); cols=[i for i,x in enumerate(h) if x!='-']
seq=''.join(Path('genes/human/ERMARD/ERMARD-uniprot.txt').read_text().split('CRC64;')[-1].split()).removesuffix('//')
assert h.replace('-','')==seq[:664] and len(seq)==678
for leaf in t.leaves_below(t.root):
 v=t.leaf(leaf); other=a[leaf].upper()
 match=lambda pos:sum(other[i]==h[i] for i in pos)
 print(f"{v.organism} | {v.accession} | {t.ptn_of[leaf]} | {match(cols)}/664 | {match(cols[389:410])}/21 | {match(cols[586:607])}/21 | {''.join(other[i] for i in cols[586:607])}")
```
