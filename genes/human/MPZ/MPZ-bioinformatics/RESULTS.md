# Human myelin protein zero

Run `python records.py` and `python comparators.py` from this directory with Python, requests and openpyxl. The scripts retrieve public records and write the two tab-separated tables. The GO, UniProt mapping and Reactome services can change between runs.

## Structural and localization evidence

PDBe identifies chain A in 8IIA as the extracellular domain of human P0 expressed in *Escherichia coli* B. The crystal structure and biochemical membrane experiments concern the ectodomain. The independent membrane-stacking study used full-length P0 purified from bovine peripheral myelin. [Human ectodomain study](https://pubmed.ncbi.nlm.nih.gov/37699394/) · [Bovine membrane-stacking study](https://pubmed.ncbi.nlm.nih.gov/30679613/)

The adult zebrafish brain and optic nerve myelin dataset includes A0A2R8QN30 in row 3 of the FASP MSe worksheet. This is the same accession as the zebrafish SF7 leaf in the PANTHER family member table. The study identifies two abundant P0 paralogs. The accession match concerns one of them and establishes its presence in central nervous system myelin. [Proteomics study](https://pubmed.ncbi.nlm.nih.gov/33898427/) · [Supplementary Table 1](https://figshare.com/articles/dataset/14386115)

## Annotation sources

The mapping table preserves the generic InterPro membrane mapping, the two UniProt location mappings, and the QuickGO path from chemical synaptic transmission to synapse. Reactome identifies the expressed MPZ product in the plasma membrane. Table S4 from the human extracellular protein screen identifies MPZ and IL6R with each protein used as bait. [Reactome event](https://reactome.org/content/detail/R-HSA-9614787) · [Interaction screen](https://pubmed.ncbi.nlm.nih.gov/32822567/)

The comparison queries include descendants. Human PMP22 and MBP each have one compact-myelin annotation. Human PVR has two cell adhesion molecule binding annotations, including an IPI. Human MPZ and mouse and rat Mpz have zero for both terms. The proposed human MPZ annotations draw on the experiments cited in the gene review.
