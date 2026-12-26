# Human bL17m annotation evidence

The mitochondrial 39S structure positions canonical bL17m against the large-subunit RNA and bL19m. The alternative E9PKV2 sequence lacks canonical Tyr62; its incorporation into an assembled ribosome remains unresolved.

- PMID:38769321 — “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.”
- `human/MRPL17/MRPL17-bioinformatics/structure.tsv` — `contact	7qi4	16S mitochondrial rRNA Asp116 OD2	O	ASP116 OD2 (polymer 116)	A	G2453 O2' (polymer 780)	2.61 Å	2`
- `human/MRPL17/MRPL17-bioinformatics/structure.tsv` — `contact	7qi4	Large ribosomal subunit protein bL19m Tyr62 OH	O	TYR62 OH (polymer 62)	Q	GLU272 OE2 (polymer 272)	2.18 Å	1`
- `human/MRPL17/MRPL17-bioinformatics/clone.tsv` — `UniProtKB	E9PKV2	142	aligned to	Q9NRX2	identical canonical spans	1-58, 82-165`
- `human/MRPL17/MRPL17-bioinformatics/inventories.tsv` — `MitoCoP Table S1	(A) All protein groups	635	MRPL17	Protein Group ID=1508	Protein IDs=E9PKV2	All gene names=MRPL17	MitoCoP=1	Manually validated MitoCoP components=unreported	Methods of manual validation=unreported	Category=unreported	Carbonate: # valid ratios=0	Sonication: # valid ratios=0`

Human mitoribosomes attach to the inner membrane through mL45. bL17m joins its assembly module. The canonical MRPL17 group has an ambiguous extraction profile. The accepted 39S component rows entail the matrix, which is retained in both core functions.

- PMID:38992089 — “Human mitoribosomes are associated with the inner mitochondrial membrane by mL45, which forms, with bL17m, bL19m and mL39, a subassembly of the A module that is further supplied with bL32m (Extended Data Fig. 10a).”
- PMID:34800366 — “We classified >8,000 proteins in mitochondrial preparations of human cells and defined a mitochondrial high-confidence proteome of >1,100 proteins (MitoCoP).”
- `human/MRPL17/MRPL17-bioinformatics/inventories.tsv` — `MitoCoP Table S1	(A) All protein groups	636	MRPL17	Protein Group ID=10768	Protein IDs=Q9NRX2	All gene names=LIP2;MRPL17	MitoCoP=1	Manually validated MitoCoP components=unreported	Methods of manual validation=unreported	Category=Ambiguous	Carbonate: # valid ratios=4	Sonication: # valid ratios=4`
- PMID:33174596 — “MitoCarta3.0 presents a revised inventory which is further annotated for sub-mitochondrial localization based on integrated analysis and MitoPathway membership based on literature curation.MitoCarta and MitoCarta2.0 have been widely used over the past decade, but the inventory is incomplete for certain classes of proteins and is also known to contain co-purifying proteins.”
- `human/MRPL17/MRPL17-bioinformatics/inventories.tsv` — `MitoCarta3.0	A Human MitoCarta3.0	178	MRPL17	Q9NRX2	Matrix	literature, APEX_matrix, targetP signal+, yeast mito homolog++, Rickettsial homolog, mito protein domain, coexpression, MS/MS`
- `human/MRPL17/MRPL17-bioinformatics/matrix_location.tsv` — `QuickGO	GO:0005762 part_of GO:0005761	GO:0005761 part_of GO:0005759`

Both HuRI pairs retain their own validated human two-hybrid record. The screen does not assign a pair-specific molecular activity.

- PMID:32296183 — “Here we present a human 'all-by-all' reference interactome map of human binary protein interactions, or 'HuRI'.”
- `human/MRPL17/MRPL17-bioinformatics/interactions.tsv` — `Q9NRX2	32296183	P52597	P52597	Q9NRX2	validated two hybrid	none	EBI-24528908`
- `human/MRPL17/MRPL17-bioinformatics/interactions.tsv` — `Q9NRX2	32296183	Q8WUN7	Q8WUN7	Q9NRX2	validated two hybrid	none	EBI-24640841`

The LIP2 clone isolated in the LYST screen matches the mature bL17m sequence. The published Table 3 assigns AF141338 to a specific LYST fragment; the separate target-specific full-text request identifies the table block.

- PMID:11984006 — “Twenty-one proteins that interact with LYST were identified in yeast two-hybrid screens.”
- `human/MRPL17/MRPL17-bioinformatics/clone.tsv` — `ENA	AF141338.1	AAG49441.1	184	canonical	Q9NRX2	175	clone 18-184	canonical 9-175	identities=167	mismatches=0	gaps=0`
