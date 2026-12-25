# Triosephosphate isomerase in P. falciparum 3D7

## Enzyme activity

PF3D7_1439900 (PF14_0378, Q7KQM0) encodes a 248-residue TPI. Ranie et al. identify both the construct and the expression host. “The P. falciparum TPI gene was cloned into the expression vector pTrc99A and hyperexpressed as an unfused protein in Escherichia coli. The 28-kDa protein was shown to be catalytically active.” The abstract identifies the parasite to species level. [PMID:7903426](https://pubmed.ncbi.nlm.nih.gov/7903426/)

The donor for the manual activity transfer is Q07412, a species-level record. I compared its canonical amino acid sequence with Q7KQM0 on 2026-12-25. Removing FASTA headers and joining the sequence lines yields the same 248 residues in each record (SHA-256 of the uppercase sequence, without a trailing newline, `46a25dcbd8fd7abea939ce1da50314f401d8cdf2d7fd0534faf8ba291ab97af3`). This establishes sequence identity independently of the isolate used for expression. [Q07412 FASTA](https://rest.uniprot.org/uniprotkb/Q07412.fasta) · [Q7KQM0 FASTA](https://rest.uniprot.org/uniprotkb/Q7KQM0.fasta)

## Locus and pathway

Bozdech et al. studied HB3. “By analyzing the complete asexual intraerythrocytic developmental cycle (IDC) transcriptome of the HB3 strain of P. falciparum, we demonstrate that at least 60% of the genome is transcriptionally active during this stage.” Figure 2D places PF14_0378 in the glycolytic group. The authors distinguish the other homologue explicitly. “In another case, the malaria genome sequencing consortium has predicted two homologues of triose phosphate isomerase, PF14_0378 and PFC0381w. The latter is not detected by our analysis, suggesting that this gene is utilized in another developmental stage or may be a nonfunctional, redundant homologue.” Their observation is specific to this transcript series. The enzymatic activity comes from the recombinant-protein paper. [PMID:12929205, Figure 2D](https://doi.org/10.1371/journal.pbio.0000005) · [PMID:7903426](https://pubmed.ncbi.nlm.nih.gov/7903426/)

The reaction supplies glyceraldehyde 3-phosphate for glycolysis. A reversible triose-phosphate reaction alone cannot establish net glucose synthesis. Gardner et al. identify their clone in the abstract. “Here we report an analysis of the genome sequence of P. falciparum clone 3D7.” In the Carbohydrate metabolism section they write, “A gene encoding fructose bisphosphatase could not be detected, suggesting that gluconeogenesis is absent, as are enzymes for synthesis of trehalose, glycogen or other carbohydrate stores.” The second passage has an open full-text verification request. It is a genome-based prediction. [PMID:12368864](https://doi.org/10.1038/nature01097)

Four GeneDB ISS process rows cite a sequencing study. Hall et al. state, “Here we report the sequence of chromosomes 1, 3-9 and 13 of P. falciparum clone 3D7--these chromosomes account for approximately 55% of the total genome.” UniProt places PF3D7_1439900 on chromosome 14. All four GOA rows have an empty WITH/FROM field. Independent data support glycolysis. Shared carbon intermediates alone give insufficient support for assigning this enzyme to the pentose-phosphate shunt or fatty acid biosynthesis. [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/) · [UniProt record](TPI-uniprot.txt) · [GOA rows](TPI-goa.tsv)

## PAINT

The four IBAs descend from PTN000474559 in PTHR21139. The 3D7 protein is in subfamily SF2 and is itself one of the 16 activity seeds. The three gluconeogenesis seeds (mouse, E. coli and M. tuberculosis) span both root branches. The family review addresses pruning in divergent paralogs. The question for this recipient is whether the conserved enzyme participates in net gluconeogenesis in this organism. A candidate PAINT request is to check the GO:0006094 transfer specifically to Q7KQM0. [Recipient tree](TPI-phylo.yaml) · [Family review](../../../interpro/panther/PTHR21139/PTHR21139-review.yaml)

The review retains QuickGO’s current label “glycolysis” for GO:0006096. The local validator expects “glycolytic process” for the same identifier. [QuickGO](https://www.ebi.ac.uk/QuickGO/term/GO:0006096)
