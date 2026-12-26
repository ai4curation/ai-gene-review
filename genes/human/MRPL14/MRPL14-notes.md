# MRPL14 evidence

Human uL14m contributes to the intersubunit interface. In 7QI4 Tyr61 contacts 16S rRNA and His52 reaches 12S rRNA across the subunit junction. Residue labels and polymer positions are preserved in the coordinate extract.

- PMID:38769321 — “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.”
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `contact	7qi4	16S mitochondrial rRNA Tyr61 OH	L	TYR61 OH (polymer 61)	A	U3049 OP1 (polymer 1376)	2.55 Å	2`
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `contact	7qi4	12S mitochondrial rRNA	L	HIS52 CE1 (polymer 52)	AA	A1505 OP1 (polymer 857)	3.60 Å	2`

In the native 39S assembly intermediate, human uL14m contacts MALSU1. Arg118 approaches MALSU1 Asp200 in 5OOM.

- PMID:28892042 — “Here, we report the structures of two late-stage assembly intermediates of the human mitoribosomal large subunit (mt-LSU) isolated from a native pool within a human cell line and solved by cryo-EM to ∼3-Å resolution.”
- PMID:28892042 — “The face of the 5-stranded β-sheet of MALSU1 packs perpendicularly against the terminal helix of uL14m, consistent with mutations known to disrupt binding between bacterial RsfS and uL1418 (Fig. 2B).”
- `human/MRPL14/MRPL14-bioinformatics/structure.tsv` — `contact	5oom	Mitochondrial assembly of ribosomal large subunit protein 1 Arg118 NH1	L	ARG118 NH1 (polymer 118)	u	ASP200 OD2 (polymer 200)	3.34 Å	3`

The HeLa localization assay used tagged L14mt. A separate complementation assay identified its mitochondrial interaction with C7orf30.

- PMID:22829778 — “For localization studies, Hela cells were transfected (100 ng, each plasmid) with mCherry-tagged C7orf30 or L14mt using Promofectin (Promokine, Germany).”
- PMID:22829778 — “(G) Bi-molecular fluorescence complementation (BiFC) reveals the interaction of mtRsfA (C7orf30) and L14mt in mitochondria.”

Table S1 lists MRPL14 as a class II candidate in the human poly(A)-RNA capture. Its structural 16S interaction has independent evidence.

- PMID:22681889 — “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.”
- PMID:22681889 — “Application to a human embryonic kidney cell line identified close to 800 proteins.”
- `human/MRPL14/MRPL14-bioinformatics/mrna_capture.tsv` — `PMID:22681889	identified proteins	612	MRPL14	NP_115487	Q6P1L8	Class II	mean log2FC=2.5683656723333335`

The membrane-associated translating particle and the peripheral extraction profile explain the secondary inner-membrane calls. The core activities take place in the matrix. The large-subunit annotations already entail this location.

- PMID:33602856 — “We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.”
- PMID:33602856 — “Mitochondrial ribosomes (mitoribosomes) are tethered to the mitochondrial inner membrane to facilitate the cotranslational membrane insertion of the synthesized proteins.”
- PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).”
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCoP Table S1	(A) All protein groups	632	MRPL14	Protein Group ID=7187	Protein IDs=Q6P1L8	All gene names=MRPL14;MRPL32;RPML32	MitoCoP=1	Manually validated MitoCoP components=unreported	Methods of manual validation=unreported	Category=Peripheral	Carbonate: # valid ratios=4	Sonication: # valid ratios=4`
- PMID:33174596 — “MitoCarta3.0 presents a revised inventory which is further annotated for sub-mitochondrial localization based on integrated analysis and MitoPathway membership based on literature curation.MitoCarta and MitoCarta2.0 have been widely used over the past decade, but the inventory is incomplete for certain classes of proteins and is also known to contain co-purifying proteins.”
- `interpro/panther/PTHR21037/inventories.tsv` — `MitoCarta3.0	A Human MitoCarta3.0	528	MRPL14	Q6P1L8	Matrix	literature, APEX_matrix, targetP signal, Rickettsial homolog, mito protein domain, coexpression+, MS/MS`
- `human/MRPL14/MRPL14-bioinformatics/matrix_location.tsv` — `QuickGO	GO:0005762 part_of GO:0005761	GO:0005761 part_of GO:0005759`

## Human knockdown and assembly experiments

After depletion of MRPL14 in human fibroblasts, pulse labeling showed reduced mitochondrial translation. The paper spells the gene “MPRL14” in the result sentence. PMID:23171548 — “Treatment of immortalized human fibroblasts with a Stealth siRNA oligomer targeted against MRPL14 mRNA effectively decreased protein levels of MRPL14 by greater than 90% (Figure 5A).” PMID:23171548 — “Mitochondrial translation was clearly compromised in siRNA-MPRL14 cells (Figure 5C), and the pattern of the translation defect phenocopied that observed in C7orf30-shRNA cells (Figure 5D).”

Reciprocal co-immunoprecipitation detected the association with C7orf30 (MALSU1). Sucrose fractionation of the tagged rescue line also revealed a light MRPL14 pool. PMID:23171548 — “The reciprocal immunoprecipitation using an MRPL14 antibody successfully pulled down endogenous C7orf30 in HEK293 cells (Figure 4B).” PMID:23171548 — “Further support for an interaction between C7orf30 and MRPL14 came from our sucrose density sedimentation analysis of the shRNA-A2-C2 knockdown line rescued with C7orf30-FLAG.” PMID:23171548 — “Immunoblot detection of MRPL14 in the same experiment clearly detected an expanded pool of MRPL14 in the less dense top three fractions compared with the sedimentation pattern of MRPL14 in control cells (Figure 3B).”

An independently resolved assembly intermediate places the anti-association module next to uL14m. PMID:35177605 — “Additionally, this mtLSU intermediate contains density proximal to uL14m and bL19m corresponding to the MALSU1: L0R8F8 :mtACP anti-association module (Fig. 5a and Supplementary Fig. 5 ).”
