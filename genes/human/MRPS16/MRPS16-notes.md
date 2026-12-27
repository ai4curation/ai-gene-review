# MRPS16 annotation decisions

## Small-subunit structure and assembly

The human 3J9M and 7QI4 structures place bS16m Asn39 next to the phosphate of 12S rRNA A841 at 2.54 and 2.42 Å respectively. The interface contains 62 and 64 residue–nucleotide pairs within 4 Å. The chain mapping and atom selections are recorded separately for each structure. [Deposited chain assignments](MRPS16-bioinformatics/mappings.tsv) · [Coordinate results](MRPS16-bioinformatics/structure.txt)

Human assembly intermediates place bS16m beside mS40 in the B5 cluster. “Assembly of the B5 cluster starts with the formation of three modules B2–B4; association of the foot MRPs mS27 and mS34 (B3) initiates cluster biogenesis, which is followed by recruitment of mS22–mS25 (B2) and uS17m–mS26 (B4), with mS40 and bS16m then finally joining.” [PMID:38992089](https://pubmed.ncbi.nlm.nih.gov/38992089/)

Patient evidence links MRPS16 loss to small-subunit disruption. “The defect was associated with marked reduction of the 12S rRNA transcript level likely attributed to a nonsense mutation in the MRPS16 gene.” [PMID:15505824](https://pubmed.ncbi.nlm.nih.gov/15505824/) “The loss of either MRPS16 or MRPS22 was accompanied by the loss of most of another small subunit protein MRPS11.” [PMID:18539099](https://pubmed.ncbi.nlm.nih.gov/18539099/)

The mammalian small-subunit study supports refinement of its translation annotation to mitochondrial translation. “Fourteen of this group of proteins are homologs of the Escherichia coli 30 S ribosomal proteins S2, S5, S6, S7, S9, S10, S11, S12, S14, S15, S16, S17, S18, and S21.” [PMID:11279123](https://pubmed.ncbi.nlm.nih.gov/11279123/) The separate IPR000307 translation mapping also covers bacterial and plastid proteins. [InterPro2GO mapping](MRPS16-bioinformatics/mappings.tsv)

## Shared iron–sulfur cluster

In 7QI4, bS16m Cys26 is 2.31 Å from FE1 of the cluster shared with mS25 Cys139, Cys141 and Cys149. Cys26 is observed in two structures despite the predicted UniProt transit peptide extending to residue 34. The coordinates establish the presence of this residue in the mature particle. They do not establish the cleavage site. [Coordinate results](MRPS16-bioinformatics/structure.txt) · [Observed residue ranges](MRPS16-bioinformatics/mappings.tsv)

Human HEK293T complementation separates small-subunit assembly from recovery of translation. “Using the CRISPR-Cas9 technology (Supplementary Figure S1A–E), we created stable human HEK293T cell line KOs for mS25, or bS16m (Supplementary Figure S1F-G), which maintained WT mtDNA levels (Supplementary Figure S1H).” [PMID:37823603](https://pubmed.ncbi.nlm.nih.gov/37823603/) “protein synthesis was rescued up to ∼50% of WT levels for the C26A and C26S variants, and to ∼25% for the C26D mutant, which resulted in full or 50% restoration of respiration, respectively (Figure 1K).” [PMID:37823603](https://pubmed.ncbi.nlm.nih.gov/37823603/) Cluster occupancy in the variant particles remains open.

## Location evidence

MitoCoP Table S1 lists Q9Y3D3 first in group 11850. The study compared four human cell lines. “To corroborate MitoCoP, we performed an additional multiple cell line subtractive proteomics experiment using Huh7 (human liver cells) and U2OS cells (human osteosarcoma cells) in addition to HEK293T and HeLa cells (Figure S3M).” [PMID:34800366](https://pubmed.ncbi.nlm.nih.gov/34800366/) HPA050081 shows mitochondrial and cytosolic staining in A-549, PC-3 and U2OS cells. HPA assigns the gene-level immunofluorescence score Supported. [MitoCoP table and HPA records](MRPS16-bioinformatics/records.tsv)
