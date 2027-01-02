# Human CUTC copper-binding site across PTHR12598

Both cysteines are present at the aligned positions in 45 of the 54 PANTHER 19.0 leaves. Six leaves have at least one substitution and three have at least one gap. The human nine-residue flanks map uniquely in the release alignment. The counts describe the columns corresponding to Cys31 and Cys52 in UniProt Q9NTM9 sequence version 1. A gap leaves the residue unresolved. Human alanine mutants retain some binding, so a substitution alone cannot establish loss of copper binding.

C31/C52 aligned pairs: -- 2, AC 3, C- 1, CC 45, II 1, IV 1, PV 1

| Leaf | C31/C52 aligned residues |
|---|---|
| ANOCA/Ensembl=ENSACAG00000003797.4/UniProtKB=G1KC95 | C- |
| BACCR/EnsemblGenome=BC_3071/UniProtKB=Q81BS5 | II |
| CHLRE/EnsemblGenome=CHLRE_17g732700v5/UniProtKB=A0A2K3CR36 | -- |
| EMENI/EnsemblGenome=ANIA_00017/UniProtKB=C8VRG9 | AC |
| NEUCR/EnsemblGenome=NCU01374/UniProtKB=Q1K708 | PV |
| SCLS1/Gene_ORFName=SS1G_07666/UniProtKB=A7EQR3 | -- |
| STRCO/Gene_OrderedLocusName=SCO4315/UniProtKB=Q9KXS6 | IV |
| STRCO/Gene_OrderedLocusName=SCO6117/UniProtKB=Q9Z555 | AC |
| XANCP/EnsemblGenome=XCC2913/UniProtKB=Q8P6Q4 | AC |

Reproduce with `uv run python genes/human/CUTC/CUTC-bioinformatics/compare_binding_site.py` from the repository root with the PANTHER 19.0 release.

Global sequence alignment of human Q9NTM9 and the copper-binding bacterial homolog Q87DU4 (both UniProt sequence version 1) places Ala31 and Cys52 of Q87DU4 at the positions of human Cys31 and Cys52. The script uses BLOSUM62 with gap opening and extension scores of −10 and −0.5, respectively. The bacterial copper-binding measurement therefore supplies an independent positive control for retention of the second cysteine in a copper-binding member. It also demonstrates that the first cysteine is dispensable for detectable copper binding in at least one member. The measurement does not resolve bacterial metal oxidation state or ligand geometry.
