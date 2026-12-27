# Comparing the two KT2440 methionine uptake loci

Run `python compare_met.py` with Biopython. The script uses the four KT2440 UniProt records and three versioned E. coli K-12 sequences in `ecoli.fasta`. Full-length global alignments use BLOSUM62, gap opening −10 and extension −0.5. Identity denominators exclude gap columns. K-12 NlpA is included because it is a paralog of the characterized receptor MetQ.

```text
metQ (Q88RL7) vs P28635: 111/256 identical aligned pairs (43.4%).
4YAH/metQ contact pairs: E42/E32, Y69/Y56, F86/F73, Q87/Q74, H88/H75, Y91/Y78, Y112/E99, N141/N128, R144/R131, N202/N187, T204/N189, N229/N214.
metQ (Q88RL7) vs P04846: 105/255 identical aligned pairs (41.2%).
metQ predicted mature N-terminus: D19. Precursor cysteines: none.
PP_0221 (Q88RB2) vs P28635: 110/252 identical aligned pairs (43.7%).
4YAH/PP_0221 contact pairs: E42/E41, Y69/W62, F86/F79, Q87/Q80, H88/H81, Y91/F84, Y112/N105, N141/N134, R144/R137, N202/N201, T204/F203, N229/I221.
PP_0221 (Q88RB2) vs P04846: 100/256 identical aligned pairs (39.1%).
PP_0221 predicted mature N-terminus: A25. Precursor cysteines: 19.
metI (Q88RL6) vs P31547: 107/214 identical aligned pairs (50.0%).
metI has 5 annotated transmembrane helices.
metP (Q88RB4) vs P31547: 107/212 identical aligned pairs (50.5%).
metP has 4 annotated transmembrane helices.
```

The contact pairs map the E. coli residue on the left to the KT2440 residue on the right. The template is wild-type E. coli MetQ (P28635) with bound L-methionine (4YAH, chain X, ligand MET 301). The PDB DBREF uses precursor numbering. The binding shell covers protein residues with a nonhydrogen atom within 4.0 Å of a ligand heavy atom. To regenerate the offline input, download 4YAH and run `python compare_met.py --extract-contacts 4YAH.pdb`. Pocket conservation supports recognizing methionine. An alignment cannot resolve D/L preference, binding affinity or N-terminal processing. [4YAH coordinates](https://files.rcsb.org/download/4YAH.pdb) · [Structure and binding study](https://pubmed.ncbi.nlm.nih.gov/25803078/)

`iJN1463.tsv` gives three fields from the BiGG reaction API, `bigg_id`, `name` and `results[0].gene_reaction_rule`. Both reactions include both triplets as alternatives. This is a model assignment for KT2440. The transport and binding measurements reported by Yang et al. pertain to E. coli. [L-methionine reaction](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/METabcpp) · [D-methionine reaction](https://biggdata.ucsd.edu/api/v2/models/iJN1463/reactions/METDabcpp) · [E. coli transport measurements](https://pubmed.ncbi.nlm.nih.gov/40683449/)

`TreeGrafter-19.0.tsv` contains the verbatim lines ending in PTN002411756 (MetI) and PTN002411755 (MetP) from PANTHER 19.0. Each names the subfamily and its propagated terms. [TreeGrafter release, 2026-08-28](https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-08-28/PAINT_TreeGrafter_Annotations_TOTAL.txt.gz)
