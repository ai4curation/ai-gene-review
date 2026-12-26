# MRPL49 evidence and annotation decisions

## Human large-subunit interfaces

Human mL49 contacts 16S rRNA in 7QI4 and 6ZM5. The structures yield 36 and 35 protein–nucleotide pairs within 4 Å, respectively. In 7QI4 mL49 also contacts uL15m and uL4m. The coordinate table gives both deposited author and polymer numbering. “We present a 2.2 Å resolution structure of human mitoribosome together with validated mitoribosomal RNA (rRNA) modifications, including aminoacylated CP-tRNAVal.” [PMID:38769321](https://pubmed.ncbi.nlm.nih.gov/38769321/). [Coordinate measurements](MRPL49-bioinformatics/structure.tsv)

In both human structures Arg88 and His92 are more than 5 Å from RNA. Neighboring Asn93 and Tyr97 make direct contacts in both. The patient study places Arg88 and His92 in the intervening loop. “Structurally, residues Arg88 and His92 are situated at a beta-hairpin loop of the MRPL49 protein, which forms part of the protein interface with 16S rRNA (Figure 3C).” [PMID:40043708](https://pubmed.ncbi.nlm.nih.gov/40043708/). [Residue measurements](MRPL49-bioinformatics/structure.tsv)

Patient fibroblasts had reduced 16S rRNA and preferential loss of the large subunit. The abundance measurements leave open whether either substitution changes RNA affinity. “The levels of 16S rRNA were significantly reduced in the cells from both individuals with MRPL49 variants compared to the 16S rRNA levels in control fibroblasts (p < 0.0001 and p = 0.0327; Figure 4A).” [PMID:40043708](https://pubmed.ncbi.nlm.nih.gov/40043708/). “In F1:II-1, we observed decreases of ∼15% in mt-SSU and 60% in mt-LSU. In F9:II-1, the decrease was more pronounced, with reductions of ∼40% in mt-SSU and 70% in mt-LSU.” [PMID:40043708](https://pubmed.ncbi.nlm.nih.gov/40043708/).

## Matrix location and the OXA1L experiment

The human OXA1L tail was assayed with bovine ribosomes. “Bovine mitochondria, mitochondrial 55 S ribosomes and ribosomal subunits (28 S and 39 S) were prepared as described previously (18).” Table 1 reports four mL49 peptides. Two distinguish bovine Q5EA71 from human Q13405 and two are shared. [PMID:20601428, Materials and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2934699/#T1) · [UniProt sequence comparison](MRPL49-bioinformatics/orthologs.tsv)

Human Q13405 maps to chain g in the isolated large subunit 3J7Y and the intact ribosome 3J9M. MitoCarta row 243 assigns Q13405 to the matrix. MitoCoP group 5906 contains four identifiers and has an ambiguous extraction profile. The accepted 39S rows entail the matrix through the mitochondrial ribosome. [Accession mappings](MRPL49-bioinformatics/orthologs.tsv) · [Inventory records](MRPL49-bioinformatics/inventories.tsv) · [QuickGO relationships](MRPL49-bioinformatics/matrix_location.tsv)

The 13 Reactome inner-membrane rows descend from a complex that includes the 39S subunit. The structural study reports how the translating human ribosome docks. “We report cryo-electron microscopy structures of human mitoribosomes with nascent polypeptide, bound to the insertase oxidase assembly 1-like (OXA1L) through three distinct contact sites.” [PMID:33602856](https://pubmed.ncbi.nlm.nih.gov/33602856/). The nearest modeled mL49 and OXA1L atoms in 6ZM5 are 35.30 Å apart. This distance describes the modeled insertase and gives no measurement to lipid. [Reactome paths](MRPL49-bioinformatics/participants.tsv) · [Coordinate measurements](MRPL49-bioinformatics/structure.tsv)

## Source mappings and interaction screens

IPR007740 and PF05046 identify Q13405 as a mitochondrial large-subunit protein. The InterPro2GO lines emit ribosome, translation and structural constituent of ribosome. The signature description gives the compartment for the two refinements. [Mapping lines and entry descriptions](MRPL49-bioinformatics/sources.tsv)

The source rows retain the exact screened partners, including BDNF isoform P23560-2. The reciprocal RPL19 coimmunoprecipitations include a spoke-expanded record. These assays do not establish a partner-specific molecular function. [IntAct interaction records and detection methods](MRPL49-bioinformatics/interactions.tsv)
