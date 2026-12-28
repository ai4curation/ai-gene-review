# Conservation of PHPT1 residues in PTHR12258

The PANTHER 19.0 alignment contains all 48 leaves in the family tree. Human Q9NRX4 is the anchor. The human mutational study found loss of detectable peptide hydrolysis for H53A and H102A, a roughly tenfold reduction for R45A, a smaller reduction for R78A and little change for H81A (PMID:16219293).

H53 is conserved in 48 of 48 leaves. H102 is conserved in 45 of 48 leaves. The two Dictyostelium sequences carry isoleucine or leucine at the H102 column, and both also substitute alanine at R45. The medaka sequence has a gap at H102. A gap leaves that residue unresolved. All three sequences on the SAR/HA_supergroup branch retain R45, H53 and H102. The nematode catalytic seed P90861 in SF5 retains all five assayed residues.

| Subfamily | Leaves | R45 | H53 | R78 | H81 | H102 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SF5 | 24 | 21 | 24 | 18 | 17 | 22 |
| SF10 | 17 | 17 | 17 | 17 | 16 | 16 |
| SF11 | 7 | 7 | 7 | 0 | 7 | 7 |

Counts indicate exact residue matches at the aligned human position. Conservation supports ancestral catalytic capacity. It cannot establish activity on a particular substrate, subcellular localization or a motility phenotype. Testing both Dictyostelium proteins would distinguish altered specificity from loss of the human-like reaction.

Run `python genes/human/PHPT1/PHPT1-bioinformatics/compare_sites.py` from the repository root with the pinned PANTHER database to reproduce `sites.tsv`. The script maps canonical human positions to the release alignment with `embed_row`, checks the five positions in the human sequence and reports each aligned residue, including gaps.
