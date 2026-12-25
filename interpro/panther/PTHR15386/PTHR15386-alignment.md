# PTHR15386 alignment

All 12 release-tree leaves from 11 species belong to PTHR15386:SF0. The Amniota gain at PTN000395351 covers eight of these leaves.

PANTHER 19.0 TreeGrafter match columns. Read the family with PantherRelease.tree and PantherRelease.alignment. For each leaf below the root, compare its alignment row with the O95073 row, retaining only columns with an amino acid in both. The last column is identical amino acids divided by the number compared.

```text
Organism | UniProt accession | PAINT leaf | Subfamily | Identical/compared
HUMAN | O95073 | PTN002495930 | PTHR15386:SF0 | 299/299
MACMU | A0A5F7ZDG9 | PTN008355437 | PTHR15386:SF0 | 298/299
MOUSE | Q8BKE5 | PTN002310386 | PTHR15386:SF0 | 263/299
RAT | D3ZXW3 | PTN001034898 | PTHR15386:SF0 | 257/297
BOVIN | E1BJC3 | PTN000395361 | PTHR15386:SF0 | 292/299
MONDO | F7EF83 | PTN000395363 | PTHR15386:SF0 | 252/298
CHICK | A0A1D5NUT3 | PTN002692679 | PTHR15386:SF0 | 232/297
ANOCA | G1KC66 | PTN001434533 | PTHR15386:SF0 | 229/297
XENLA | A0A1L8FTF2 | PTN009024739 | PTHR15386:SF0 | 172/297
XENLA | A0A1L8FZK2 | PTN009024740 | PTHR15386:SF0 | 172/296
ORYLA | A0A3B3HMV0 | PTN007648096 | PTHR15386:SF0 | 147/289
DANRE | A0A0G2KEK8 | PTN002310387 | PTHR15386:SF0 | 153/283
```

## Myb/SANT-like domain records

Ten of the 12 release accessions report both PF13873 and IPR028002. The Drosophila Apt comparison is outside the release tree. Queried UniProtKB REST on 2026-12-25 by the 12 accessions above and separately by fly apt (CG5393, O16114). The columns below select PF13873 and IPR028002 from the Pfam and InterPro cross-references. An unreported cross-reference leaves the domain status open.

```text
Accession | Taxon | Pfam | InterPro
O95073 | 9606 | PF13873 | IPR028002
D3ZXW3 | 10116 | PF13873 | IPR028002
Q8BKE5 | 10090 | PF13873 | IPR028002
E1BJC3 | 9913 | unreported | unreported
A0A5F7ZDG9 | 9544 | PF13873 | IPR028002
G1KC66 | 28377 | PF13873 | IPR028002
A0A1L8FTF2 | 8355 | PF13873 | IPR028002
A0A3B3HMV0 | 8090 | PF13873 | IPR028002
A0A1L8FZK2 | 8355 | PF13873 | IPR028002
A0A1D5NUT3 | 9031 | PF13873 | IPR028002
F7EF83 | 13616 | PF13873 | IPR028002
A0A0G2KEK8 | unreported | unreported | unreported
O16114 | 7227 | PF13873 | IPR028002
```
