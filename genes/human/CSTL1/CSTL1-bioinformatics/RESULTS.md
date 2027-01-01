# Cystatin sequence motifs

Ran `python genes/human/CSTL1/CSTL1-bioinformatics/check_cystatin_motifs.py` at the project root against PANTHER 19.0 sequences (release artifact last modified 2026-03-25). Positions are one-based in full precursors. Human cystatin C (CST3) is the reference inhibitor. The two five-residue searches test a canonical first-loop motif and the more permissive core of PROSITE PS00287. PW is a separate two-residue motif. A match alone does not establish inhibition or a binding interface.

| Species | UniProt | Length | QxVxG | PROSITE core Q[LIVT][VAF][SAGQ]G | PW |
|---|---|---:|---|---|---|
| HUMAN | P01034 | 146 | QIVAG@81 | QIVAG@81 | PW@131 |
| CANLF | A0A8I3PQN0 | 138 | absent | absent | PW@123 |
| FELCA | A0A337S1F1 | 138 | absent | absent | PW@123 |
| GORGO | G3RBJ2 | 144 | absent | absent | PW@121 |
| HORSE | F7DEZ8 | 138 | absent | absent | PW@123 |
| HUMAN | Q9H114 | 145 | absent | absent | PW@122 |
| MACMU | A0A5F8A9J5 | 137 | absent | absent | PW@122 |
| MOUSE | Q80Y72 | 140 | absent | absent | PW@125 |
| PANTR | A0A2J8KX07 | 145 | absent | absent | PW@122 |
| PIG | A0A4X1V4Q5 | 137 | absent | absent | PW@122 |
| RAT | D3ZZA3 | 140 | absent | absent | PW@125 |
