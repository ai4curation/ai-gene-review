# PTHR31816 evidence notes

The PANTHER 19.0 tree places all 38 sequences in SF3, with five Drosophila melanogaster leaves. The three annotated gains are recorded in the PAINT table. The tree-node record identifies the human and fly donor branches. [Alignment and leaf table](alignment.tsv) · [PAINT records](PTHR31816-paint.tsv) · [Tree nodes](PTHR31816-tree-nodes.yaml)

The human experiment establishes a role for the GxxxG and WN motifs. [PMID:34271005](https://pubmed.ncbi.nlm.nih.gov/34271005/) “We could further locate conserved motifs within these regions and found that a GxxxG motif in the N-terminal transmembrane segment and an internal WN motif are essential for stability of MIC13, formation of the MIC10-subcomplex, interaction with MIC10- and MIC60-subcomplexes and maintenance of cristae morphology.”

The human Gly15 and Gly19 columns contain 19 and 26 glycines respectively. The human W84/N85 pair aligns to Y/N in the tested fly copy and W/N in the placozoan representative. The fly C90 column contains cysteine in two of the 38 sequences. [Release alignment, counts and representative states](alignment.tsv)

Fly MIC13 co-purifies with MIC60. [PMID:38253420](https://pubmed.ncbi.nlm.nih.gov/38253420/) “Likewise, when DmMIC60 was used as a bait, Dmel_CG41128 and DmMIC13 were pulled down (Fig 2B), indicating that Dmel_CG41128 is a part of the Drosophila MICOS complex.”

The fly C90S substitution weakens suppression of MIC10b filaments. [PMID:38253420](https://pubmed.ncbi.nlm.nih.gov/38253420/) “The suppression of filaments by DmMIC13 was reduced when its only cysteine residue (C90) was replaced by a serine residue (Fig 6D and E), further supporting the notion that in D. melanogaster, cysteine residues are key for the regulation of the oligomerization status of MIC10.”

The study also tested the human ortholog in this co-expression assay. [PMID:38253420](https://pubmed.ncbi.nlm.nih.gov/38253420/) “Upon the co-expression of the human DmMIC13 orthologue HsMIC13, most of the analyzed cells still formed filaments, suggesting that the fly homologs have co-evolved to efficiently suppress the ability of DmMIC10b to form long filaments at physiological conditions (Fig 6D and E).”

From the repository root, run `python interpro/panther/PTHR31816/alignment.py` against the pinned PANTHER 19.0 SQLite database to reproduce the table.
