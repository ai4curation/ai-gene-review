# PTHR28656 sequence and tree evidence

All 35 release 19 leaves belong to SF1. The release tree contains four Paramecium tetraurelia proteins and no Tetrahymena thermophila leaf. The current reviewed-member table includes T. thermophila Q22RH5 in SF1. Both sources identify human Q494R4 and mouse P0C7Q1. Q22RH5 anchors the structural assignment independently of its absence from the release tree.

The human–mouse alignment has 140 identities in 202 paired positions. Human DRC12 and Tetrahymena Q22RH5 share 51 identities in 179 paired positions.

Use UniProtKB sequences Q494R4 version 2 (210 residues), Q22RH5 version 2 and P0C7Q1 version 1. Globally align each complete canonical protein to human with Biopython PairwiseAligner, BLOSUM62, gap open −10 and extension −0.5 including terminal gaps. Take the first optimal alignment. Count columns with a residue on each side, then exact matches within those columns.

```text
Accession | Length | Paired residues | Identities
Q22RH5 | 187 | 179 | 51
P0C7Q1 | 202 | 202 | 140
```

For the release comparison, read PTHR28656 from PANTHER19.0.sqlite using PantherRelease.tree and PantherRelease.alignment. Walk the leaves below AN0 (Eukaryota, PTN002009538). For each leaf, count columns with letters in both its row and Q494R4, then count exact matches there. A join of the 66 tree PTN identifiers to column 2 of the 2026-08-28 PAINT IBD.gaf has zero matches.

```text
Release organism | Accession | Paired residues | Identities to human
HUMAN | Q494R4 | 199 | 199
PANTR | A0A2J8N284 | 199 | 195
GORGO | G3QL38 | 198 | 191
MACMU | F7HTM5 | 197 | 184
MOUSE | P0C7Q1 | 199 | 139
RAT | Q5FVL4 | 199 | 139
BOVIN | Q0P5D1 | 178 | 137
BOVIN | A0A452DJN6 | 199 | 157
PIG | A0A8D0R0I9 | 161 | 131
HORSE | A0A9L0TGK1 | 199 | 161
FELCA | M3VW43 | 199 | 152
CANLF | A0A8I3MAA7 | 199 | 129
MONDO | F7ECW8 | 198 | 120
XENLA | A0A1L8FLF1 | 196 | 77
XENTR | A0A8J0R5L1 | 196 | 76
DANRE | A8KB59 | 199 | 68
LEPOC | W5M6A6 | 197 | 74
CIOIN | H2XX91 | 197 | 66
BRAFL | A0A9J7HK81 | 199 | 76
STRPU | A0A7M7NCK8 | 198 | 65
NEMVE | A7SRQ0 | 114 | 36
TRIAD | B3RTQ2 | 153 | 34
MONBE | A9V4A8 | 198 | 49
BATDJ | F4P1X6 | 199 | 45
LEIMA | Q4QA99 | 158 | 29
TRYB2 | Q57YJ7 | 158 | 32
GIAIC | A8BJM8 | 167 | 29
TRIV3 | A2DNR3 | 168 | 24
PARTE | A0DEJ1 | 185 | 35
PARTE | A0E9S3 | 178 | 39
PARTE | A0BJJ8 | 178 | 41
PARTE | A0D1P5 | 185 | 35
THAPS | B8BTM8 | 170 | 31
CHLRE | A0A2K3DW17 | 158 | 40
KLENI | A0A1Y1HTW3 | 172 | 35
```
