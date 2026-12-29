# CCDC107 membrane anchor

Run `uv run python genes/human/CCDC107/CCDC107-bioinformatics/compare_anchor.py` from the repository root. The script aligns each PANTHER 19.0 sequence and three additional vertebrate UniProt sequences to the displayed human protein using local BLOSUM62 alignment. The columns correspond to the UniProt-predicted membrane helix at residues 65–85 of Q8WV48. Dashes include positions outside the aligned region.

```text
Accession	Residues aligned to human 65–85	Positions covered
A0A0Q3LU20	---------------------	0/21
A0A2I2ZNZ4	SLPLGALYTAAVVAFVLYKCL	21/21
A0A5F5XHS2	ALPLGALYTAAVVAFVLYKCL	21/21
A0A8C3SVK6	--------------FSAYKFL	7/21
A0A8I3MY52	ALPLGALYTAAVVAFVLYKCL	21/21
A0A8I6ADG1	SLSLGALYTAAIVAFVLFKCL	21/21
A0A9L0S528	ALPLGALYTAAVVAFVLYRCL	21/21
A0AA47N174	--------------------M	1/21
F1SG03	ALPLGALYTAAVVAFVLYKCL	21/21
F7GSW6	SLPLGALYTAAVVAFVLYKCL	21/21
H2QX84	SLPLGALYTAAVVAFVLYKCL	21/21
Q2NL23	ALPLGALYTAAAVAFVLYKCL	21/21
Q8WV48	SLPLGALYTAAVAAFVLYKCL	21/21
Q9DCC3	SLSLGALYTAAVVAFVLFKCL	21/21
```

All 11 mammalian reference tips cover the hydrophobic segment. Coverage ranges from zero to seven positions in the three nonmammalian models. Local alignment can miss a divergent or shifted helix. The analysis establishes neither loss of membrane insertion outside mammals nor localization to a particular membrane.

## Whole-sequence hydrophobicity

The script scans every contiguous 19-residue window on the Kyte–Doolittle scale. The maximum is reported for each complete sequence model.

```text
Accession	Highest mean KD (19 residues)	Interval (1-based)	Sequence
Q8WV48	2.41	5–23	VSLLGVVGLLLVSALSGVL
A0A0Q3LU20	2.53	9–27	VMVSVVLVLCVFVVMPRMF
A0A8C3SVK6	1.20	57–75	LSFYPHAVVCCWCGVFSAY
A0AA47N174	0.69	180–198	VSEELPVCGELPVCEELAV
```

The human maximum lies in the predicted cleaved signal peptide. The parrot also has a strong amino-terminal peak. Its location allows either a signal peptide or a retained anchor. The snapping turtle and hake models have weaker maxima throughout. These measurements leave a retained transmembrane segment unresolved outside the mammalian reference tips.
