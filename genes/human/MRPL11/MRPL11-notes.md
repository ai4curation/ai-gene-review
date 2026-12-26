# MRPL11 evidence and annotation decisions

## Stalk base and RNA binding

Human 7QI4 places uL11m against 16S rRNA and mL54. “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/)
The two proteins also co-isolate as an assembly intermediate. “The first subassembly (ST2) contains uL11m and mL54, the two MRPs forming the mitoribosomal stalk base (Extended Data Fig. 8a).” [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/) “Depletion of mt-rRNA does not affect formation of the ST module as revealed by coimmunoprecipitation experiments using bL12mFLAG or uL11mFLAG as baits (Extended Data Fig. 8d,e) and also supported by the accumulation of ST1 and ST2 clusters in the low-density gradient fractions (Extended Data Fig. 8f).” [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/)
Chain J spans residues 18–192 in 7QI4 and 6ZM5. Both cover the canonical segments altered in Q9Y3B7-2 and Q9Y3B7-3. The four earlier models ending at residue 157 cannot distinguish isoforms 1 and 3. [Coordinates](../../../interpro/panther/PTHR11661/rna_contacts.tsv) · [Splice features](../../../interpro/panther/PTHR11661/protein_records.tsv)

## RNA capture

The HeLa workbook identifies MRPL11 only in the crosslinked sample. “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/)
The kidney-cell preparation yields a class I identification. “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “Application to a human embryonic kidney cell line identified close to 800 proteins.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/)
Neither identification specifies the crosslinked transcript. The more specific mitochondrial rRNA contact comes from the native particle. [Primary workbook extracts](../../../interpro/panther/PTHR11661/rna_capture.tsv)

## Localization and the gene-mapping study

The structural docking experiment localizes the OXA1L-bound particle. “We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/)
The 13 Reactome participant paths reach MRPL11 through 39S. MitoCarta places the protein in the matrix. The accepted 39S term entails the matrix through the mitoribosome. [Reactome paths](../../../interpro/panther/PTHR11661/participants.tsv) · [MitoCarta and MitoCoP](MRPL11-bioinformatics/inventories.tsv) · [GO path](MRPL11-bioinformatics/matrix_location.tsv)
The original human study mapped the nuclear gene. “To investigate the possible involvement of mitochondrial ribosomal defects in human disease, we mapped nuclear genes that encode mitochondrial ribosomal proteins (MRPs).” [PMID:11543634](https://pubmed.ncbi.nlm.nih.gov/11543634/) Its deposited partial CDS encodes uL11m residues 81–141. This supports a large-subunit assignment. The mapping experiment did not measure mitochondrial translation. [ENA translation](../../../interpro/panther/PTHR11661/partial_cds.tsv)

## Human binding screens

All 37 human partner rows have positive IntAct records under the original publication and partner identifier. The mL54 binding row also has a native structural and biochemical interpretation. “The first subassembly (ST2) contains uL11m and mL54, the two MRPs forming the mitoribosomal stalk base (Extended Data Fig. 8a).” [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/) [Pair and assay identifiers](../../../interpro/panther/PTHR11661/interactions.tsv)
