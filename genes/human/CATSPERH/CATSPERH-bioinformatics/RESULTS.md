# CATSPERH N-terminal interface alignment

Mouse CATSPERH residue 3 lies on the N-terminal helix at the interface between CatSper channels. In the mouse structure its side chain could contact the adjacent copy. [PMID:41490491](https://pubmed.ncbi.nlm.nih.gov/41490491/) “Two Trp3 residues from the H0 helix of each CATSPERη are positioned to engage in π–π stacking, providing a plausible mechanism for stabilizing the η–η interface (Figs. 3F and SI Appendix, Fig. S6B).”

Run `uv run python genes/human/CATSPERH/CATSPERH-bioinformatics/compare_interface.py`. Each PANTHER 19.0 reference sequence was globally aligned to mouse D3Z338 using BLOSUM62 and gap scores −11/−1. All 12 reference tips belong to SF1. Seven carry W, four primates carry L, and the opossum carries Y at the aligned position. The bovine and opossum indices illustrate why numbering cannot be assumed identical. This analysis identifies side chains and does not measure channel clustering.

Of the four sampled primates, only human has Trp2 next to Leu3. Chimpanzee, gorilla and macaque have Arg2. Mouse has Arg2 and Trp3. The alignment fixes the sequence positions but leaves open whether a one-residue shift brings human Trp2 into the interchannel contact.

```text
accession	species	subfamily	length	N-terminus	aligned_site
E9PQX1	HUMAN	PTHR37998:SF1	116	MWLQDRIATFFF	L3
A0A2I3TJX1	PANTR	PTHR37998:SF1	116	MRLQDRIATFFF	L3
A0A2I2YV92	GORGO	PTHR37998:SF1	116	MRLLDRIATFFF	L3
A0A5F8ASK3	MACMU	PTHR37998:SF1	116	MRLRDRIATFFF	L3
D3Z338	MOUSE	PTHR37998:SF1	116	MRWRDRIAVLCF	W3
M0R6P8	RAT	PTHR37998:SF1	116	MRWRDRLAVLYF	W3
A0A3Q1LQP9	BOVIN	PTHR37998:SF1	117	MMRWRDRVAVLF	W4
A0A5G2QU61	PIG	PTHR37998:SF1	116	MRWRDRLAVLFF	W3
A0A337S7G9	FELCA	PTHR37998:SF1	116	MRWRDRLAVLFF	W3
A0A8I3PXC1	CANLF	PTHR37998:SF1	116	MRWRDRLAVLFF	W3
A0A5F8GVG5	MONDO	PTHR37998:SF1	115	RYRDRIMVLLFP	Y2
A0A6I8PAP7	ORNAN	PTHR37998:SF1	116	MLWRDRLLTLTF	W3
```
