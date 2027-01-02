# MRPL1 annotation decisions

## RNA identity

The human structure resolves uL1m and uL9m beside the departing tRNA. “In the structure, the E-tRNA is stabilized via mitochondria-specific protein elements of the C-terminal domain of uL9m and 33-residue N-terminal extension of uL1m (Fig. 8a, b).” [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/)

In 7QI5, Arg211 contacts E/E-tRNA A21 (3.18 Å) and Arg292 contacts mitochondrial 16S rRNA A2784 (2.71 Å, polymer position 1114). In 7QI6, Lys212 contacts P/E-tRNA A17 (2.25 Å). The modeled mRNA lies 39.32 Å and 30.46 Å away, respectively. Fitting 1,558 matched 16S phosphates gives an Arg211 Cα displacement of 12.89 Å. These coordinates describe the two particles. [Source and atom selections](MRPL1-bioinformatics/structures.tsv)

Castello Table S1 identifies MRPL1 among the crosslinked proteins in proliferating HeLa cells. Figure 1C reports residual rRNA and mitochondrial rRNA in the selected material. “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/)

Baltz Table S1 identifies an MRPL1 group containing Q9BYD6 (HEK293, class I). Figures 1E and S1E report 8% rRNA in the nonirradiated sample and 36% after UV irradiation. The protein identification leaves the crosslinked RNA sequence unresolved. “Application to a human embryonic kidney cell line identified close to 800 proteins.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/)

## Compartment and assembly

Human MitoCarta3.0 row 129 assigns Q9BYD6 to the matrix and records APEX_matrix evidence. MitoCoP Table S1 independently recovers the MRPL1 group (10013) and gene. [PMID:33174596, human inventory](https://pubmed.ncbi.nlm.nih.gov/33174596/) · [PMID:34800366, Table S1](https://pubmed.ncbi.nlm.nih.gov/34800366/) · [Verified workbook rows](MRPL1-bioinformatics/inventories.tsv)

The human ribosome docks to OXA1L for membrane insertion. Across 13 Reactome events the 39S subunit and MRPL1 inherit the event compartment. The participant paths do not measure membrane association of MRPL1. “We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/)

An earlier assembly study specifies which proteins its PDB model omitted. “The model is limited by the fact that mL52, bL36m, bS18m, and mS37 did not produce a sufficient number of peptides for our mass spectrometry (MS) analysis and that uL1m and bL12m are not present in the structural model we used, 3J9M.” [PMID:29444443](https://pubmed.ncbi.nlm.nih.gov/29444443/)

Flux measurements place stalk incorporation after precursor formation. “According to the flux analysis, the incorporation of uL1m into the 16S mt-rRNA moieties that scaffold the mtLSU L1 stalk occurs after the pre-mtLSU formation (Supplementary Data 7), probably after the incorporation of bL9m, the bacterial homolog of which stabilizes the stalk base40.” [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/)
