# CT55 family membership

PANTHER 19.0 assigns human CT55 and mouse Ct55 to PTHR45418. Both human MOV10 and MOV10L1 belong to PTHR10887 in that release, although the InterPro PTHR45418 reviewed-member list includes them in SF1. Both nodes in the PAINT slice map to PTHR10887. These mappings distinguish a domain match from membership in the reconciled CT55 tree.

Run `uv run python genes/human/CT55/CT55-bioinformatics/compare_family.py` from the repository root using the local PANTHER 19.0 release. The common ancestor column includes nested subfamilies. “Absent” means that the exact reviewed accession has no leaf in the release database.

```text
PTHR45418 contains 24 leaves.
PTHR45418:SF1: 14 leaves; common ancestor PTN008690656 contains 24 leaves.
PTHR45418:SF2: 2 leaves; common ancestor PTN002895866 contains 2 leaves.
PTHR45418:SF4: 2 leaves; common ancestor PTN002556600 contains 2 leaves.
PTHR45418:SF5: 6 leaves; common ancestor PTN009177477 contains 6 leaves.
Mov10 P23249: PTHR10887/AN861
MOV10 Q0V8H6: PTHR10887/AN866
Ct55 Q14BQ3: PTHR45418/AN18
mov10b.1 Q1LXK4: PTHR10887/AN892
mov10b.2 Q1LXK5: PTHR10887/AN893
MOV10 Q5ZKD7: PTHR10887/AN876
armi Q6J5K9: PTHR10887/AN1019
SDE3 Q8GYD9: PTHR10887/AN1121
CT55 Q8WUE5: PTHR45418/AN8
Mov10l1 Q99MV5: PTHR10887/AN990
MOV10L1 Q9BXT6: PTHR10887/AN986
MOV10 Q9HCE1: PTHR10887/AN858
PTN000094957 is in PTHR10887/AN842.
PTN008507816 is in PTHR10887/AN14.
```
