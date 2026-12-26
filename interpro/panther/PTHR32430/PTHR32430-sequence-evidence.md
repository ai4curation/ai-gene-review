# FNDC8 release alignment

Human Q8TC99 and mouse Q9D2H8 share 212 identical residues across 319 paired positions in the PANTHER 19.0 alignment. All 14 release leaves belong to SF1. The Amniota root PTN009136014 contains 12 placental leaves, one opossum and one anole. The opossum and anole pair with human over 221 and 197 columns, respectively. The two bovine leaves descend from duplication AN17. No node in this tree occurs in the August 28, 2026 PANTHER 19 IBD GAF.

Load PTHR32430 with PantherRelease.tree() and PantherRelease.alignment(). For each leaf under AN0, compare its alignment row with human AN7. Count columns containing a letter in both rows, then exact matches in those columns. These are aligned release sequences. The reviewed canonical human sequence contains 324 residues.

| Node | Organism | Accession | Paired | Identical |
|---|---|---|---:|---:|
| AN7 | HUMAN | Q8TC99 | 321 | 321 |
| AN8 | PANTR | H2QCP2 | 321 | 320 |
| AN9 | GORGO | G3QDN5 | 321 | 316 |
| AN10 | MACMU | F6RSZ9 | 321 | 301 |
| AN12 | MOUSE | Q9D2H8 | 319 | 212 |
| AN13 | RAT | D3Z9E8 | 319 | 212 |
| AN18 | BOVIN | Q2YDH8 | 320 | 242 |
| AN19 | BOVIN | F1MJQ7 | 320 | 243 |
| AN20 | PIG | I3LND4 | 319 | 248 |
| AN21 | HORSE | F6ZLF7 | 321 | 233 |
| AN23 | FELCA | M3VUD3 | 321 | 252 |
| AN24 | CANLF | A0A8I3NF90 | 321 | 255 |
| AN25 | MONDO | K7E556 | 221 | 89 |
| AN26 | ANOCA | A0A803SMM3 | 197 | 66 |
