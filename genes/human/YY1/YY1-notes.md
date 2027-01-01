# YY1 manual review notes

Automated Falcon/Perplexity deep research was unavailable in this checkout, so this
slice used the seeded GOA rows, cached publications, UniProt text, PAINT node
summaries, and `YY1-phylo.yaml` as primary inputs.

YY1's core annotation is the direct promoter/enhancer DNA-binding transcription
factor role. The cloning paper shows both a YY1 site-binding zinc-finger protein
and direct repressor output: [source: PMID:1655281 "When fused to the GAL4 DNA-binding domain, it is capable of repressing transcription directed by a promoter that contains GAL4-binding sites, and E1A proteins can relieve the repression and activate transcription through the fusion protein."] The BMP/Nkx2.5 paper gives
a promoter-specific activation arm through SMAD1/4: [source: PMID:15329343 "Adjacent YY1 and SMAD-binding sites within CAR3 constitute a minimal BMP response element, and interaction of SMAD1/4 with the N terminus of YY1 is required for BMP-mediated induction of CAR3."]

Two secondary arms are well supported but not the conserved core. First,
YY1/INO80 papers support a DNA-repair and chromatin-remodeler role: the
homologous-recombination paper reports that [source: PMID:18026119 "Functional assays revealed that both YY1 and INO80 are essential in homologous recombination-based DNA repair (HRR), which was further supported by the finding that YY1 preferentially bound a recombination-intermediate structure in vitro."] and the human INO80 subassembly abstract places YY1 in the HSA/PTH
domain module of the complex [PMID:21303910]. Later INO80-complex cell-cycle,
fork-recovery and oncogenic-transcription papers assayed INO80/ARP8/INO80B
rather than YY1 itself, so their direct phenotype rows are treated as
over-annotations while broad transcription parents are judged at the term level.

Second, YY1 can bind long noncoding Xist RNA and help dock Xist onto chromatin;
this supports the lncRNA-binding and chromatin context rows without making Xist
biology the core function: [source: PMID:21729784 "Specific YY1-to-RNA and YY1-to-DNA contacts are required to load Xist particles onto X. YY1 interacts with Xist RNA through Repeat C."]

The Human Protein Atlas YY1 subcellular page for ENSG00000100811-YY1 reports:
"Mainly localized to the nucleoplasm. In addition localized to the nucleoli
fibrillar center and nuclear bodies."
Recorded from the HPA version 26.0 subcellular page at
https://www.proteinatlas.org/ENSG00000100811-YY1/subcellular on 2026-12-12.

The IFNB1 rows are target-specific. The remote-control promoter paper places YY1
and YY2 at the far-upstream HS1/HS2 sites [source: PMID:16260628 "Our present study delineates the interplay of factors YY1 and YY2 as it occurs at the sites at -3 kb and -2 kb (otherwise called HS1 and HS2), consistent with the idea that the novel factor YY2 antagonizes the negative actions exerted by YY1."], while
PMID:22065573 gives direct TLR3/IFN-beta repression evidence and justifies the
specific negative-regulation row; the parent negative gene-expression row is true
but too broad beside the accepted negative RNA polymerase II transcription arm.

Several Ensembl and Reactome projections were left `UNDECIDED` where the row
asserts a mouse/rat- or pathway-specific subnuclear or process context that was
not directly rechecked here. All bare `GO:0005515` IPI rows were removed under
the repository protein-binding policy while preserving their distinct
WITH/FROM seeds.

YY1 also associates with the EED-containing Polycomb silencing complex. Satijn
et al. link the YY1-EED interaction to the complex at target DNA, supporting
the two PcG annotations and the chromatin-silencing-complex annotation as
secondary roles. [PMID:11158321](https://pubmed.ncbi.nlm.nih.gov/11158321/)
