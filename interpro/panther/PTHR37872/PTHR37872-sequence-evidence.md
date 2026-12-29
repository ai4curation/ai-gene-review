# FREY1 alignment in PANTHER 19.0

Human C9JXX5 and mouse Q8CF31 share 80 identical residues in 98 paired alignment columns. All nine placental mammal leaves fall in SF1. Mouse P11, R12, S16, A25, G26 and R30 align to human P11, R12, S16, A24, V25 and R29, respectively.

Load PTHR37872 with PantherRelease.tree() and PantherRelease.alignment() from the release 19.0 SQLite database. Traverse the leaves below AN0. Count identities against AN4 at columns with a residue in both rows. To reproduce the last column, select the alignment columns occupied by residues 11, 12, 16, 25, 26 and 30 of ungapped AN8.

| Node | Organism | UniProt | Paired with human | Identical | Mouse-site equivalents |
|---|---|---|---:|---:|---|
| AN4 | HUMAN | C9JXX5 | 98 | 98 | P R S A V R |
| AN5 | PANTR | A0A2I3T3H1 | 98 | 97 | P R S A V R |
| AN6 | GORGO | G3RYK0 | 98 | 93 | P R S A V R |
| AN8 | MOUSE | Q8CF31 | 98 | 80 | P R S A G R |
| AN9 | RAT | D4A7F4 | 97 | 80 | P R S A G R |
| AN12 | BOVIN | A5PK62 | 98 | 84 | P R S A A R |
| AN13 | PIG | A0A8W4FI82 | 98 | 83 | P R S A A H |
| AN15 | FELCA | A0A337SQQ8 | 98 | 83 | P R S A A G |
| AN16 | CANLF | A0A8I3Q825 | 98 | 85 | P R S A A H |

In the nine aligned orthologs, mouse and rat alone retain Gly at the mouse G26 column. At the mouse R30 column, pig and dog carry His and cat carries Gly.
