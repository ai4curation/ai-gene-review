# MRPS23 annotation decisions

## RNA association in cells and in the mitoribosome

Castello et al. recovered MRPS23 in the crosslinked HeLa sample and did not detect it in the control (Table S1, row 752, ENSG00000181610). “Employing two complementary protocols for covalent UV crosslinking of RBPs to RNA, we describe a systematic, unbiased, and comprehensive approach, termed "interactome capture," to define the mRNA interactome of proliferating human HeLa cells.” [PMID:22658674](https://pubmed.ncbi.nlm.nih.gov/22658674/)

Baltz et al. report Q9Y3D9 as the accession for protein group 601 in Table S1, row 83. “We developed a photoreactive nucleotide-enhanced UV crosslinking and oligo(dT) purification approach to identify the mRNA-bound proteome using quantitative proteomics and to display the protein occupancy on mRNA transcripts by next-generation sequencing.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/) “Application to a human embryonic kidney cell line identified close to 800 proteins.” [PMID:22681889](https://pubmed.ncbi.nlm.nih.gov/22681889/)

Both studies support retaining their RNA-binding observations. Neither assigns a transcript to MRPS23. The assayed protein identifiers and sample calls are available in [tables.tsv](MRPS23-bioinformatics/tables.tsv).

The human small subunit supports a more specific annotation for 12S rRNA binding. “The highly divergent ribosomes of human mitochondria (mitoribosomes) synthesize 13 essential proteins of oxidative phosphorylation complexes. We have determined the structure of the intact mitoribosome to 3.5 angstrom resolution by means of single-particle electron cryogenic microscopy.” [PMID:25838379](https://pubmed.ncbi.nlm.nih.gov/25838379/) “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/) Chain AS makes ten residue-pair contacts within 4 Å of 12S rRNA in 3J9M and sixteen in 7QI4. In 7QI4, the nearest modeled mRNA atom is 24.81 Å from the protein. The distance applies to that ribosomal state. [structure.txt](MRPS23-bioinformatics/structure.txt)

## Human fibroblast evidence

The two substitutions at Pro40 have different functional evidence. “Pt276 harbored a homozygous c.119C>G (p.P40R) mutation in MRPS23 (NM_016070) (Figs 3A and S13).” [PMID:26741492](https://pubmed.ncbi.nlm.nih.gov/26741492/) “(B and C) Complementation assay in Pt276 fibroblasts and normal control (fHDF).” [PMID:26741492](https://pubmed.ncbi.nlm.nih.gov/26741492/) “Mitochondrial fractions were isolated from fibroblasts with established stable expression of MRPS23 using a lentiviral expression system.” [PMID:26741492](https://pubmed.ncbi.nlm.nih.gov/26741492/) “A complementation assay rescued the defect in complexes I and IV (Figs 3B and S13) and restored mitochondrial 12S rRNA/16S rRNA expression (Fig 3C).” [PMID:26741492](https://pubmed.ncbi.nlm.nih.gov/26741492/)

The Pro40Leu study measured respiratory-chain activities in patient cells. “In this study, we identified eight patients from five Hmong families with the same MRPS23 c.119C>T; p.P40L germline variant and characterized their clinical manifestations and metabolic profiles from cultured fibroblasts.” [PMID:38086984](https://pubmed.ncbi.nlm.nih.gov/38086984/) “In vitro assays of cultured fibroblasts showed combined respiratory chain complex deficiency with low activities of complexes I and IV.” [PMID:38086984](https://pubmed.ncbi.nlm.nih.gov/38086984/) Pro40 contacts the uS2m backbone near Thr233 in both human structures. The deposited coordinates represent the wild-type interface. [structure.txt](MRPS23-bioinformatics/structure.txt)

## Organelle and membrane assignments

The human mitochondrial proteome study lists Q9Y3D9 as the sole and leading accession in Table S1, group 11855. “To corroborate MitoCoP, we performed an additional multiple cell line subtractive proteomics experiment using Huh7 (human liver cells) and U2OS cells (human osteosarcoma cells) in addition to HEK293T and HeLa cells (Figure S3M).” [PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) [sources.tsv](MRPS23-bioinformatics/sources.tsv)

The eleven Reactome events each contain the human 28S subunit and its mS23 component. “Mitochondrial ribosomes (mitoribosomes) are tethered to the mitochondrial inner membrane to facilitate the cotranslational membrane insertion of the synthesized proteins. We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/) “Thus, the interaction between OXA1L and mitoribosomes is mediated by mitoribosome-assembled mL45.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/) Each membrane annotation describes mS23 as part of this particle. [participants.tsv](MRPS23-bioinformatics/participants.tsv)

The growth phenotype in liver cancer models remains outside the proposed core functions. “In addition, the downregulation of mitochondrial ribosomal protein S23 decreased the proliferation of hepatocellular carcinoma in vitro and in vivo.” [PMID:28714366](https://pubmed.ncbi.nlm.nih.gov/28714366/)

## Electronic annotations

IPR023611 identifies a domain of an animal mitochondrial small-subunit protein. Its source description supports refining the ribosome and translation annotations to the mitochondrial small subunit and mitochondrial translation. The separate mapping lines, signature description and HPA location call are in [sources.tsv](MRPS23-bioinformatics/sources.tsv).
