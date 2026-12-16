# APOA5 curation notes

- Reviewed APOA5 as the human PTHR18976:SF13 member that still lacked an ai-gene-review entry.
- Kept APOA5's core as secreted VLDL/HDL/chylomicron lipid and heparan-sulfate/receptor binding, lipoprotein lipase activation, and triglyceride-rich lipoprotein clearance.
- Accepted the existing PAINT LDL IRD on the Tetrapoda APOA5 branch and requested added IRDs at the same branch only for cholesterol transfer and cholesterol efflux. Direct human APOA5 work supports triglyceride-rich lipoprotein metabolism, UniProt explicitly says APOA5 does not enhance macrophage cholesterol efflux but does poorly activate LCAT, and the family review therefore leaves the broad cholesterol-metabolism, phospholipid-efflux and LCAT rows unresolved or sound rather than pruning them.
- Kept the early endosome, late endosome and trans-Golgi rows as non-core fates after SORL1/sortilin-mediated uptake, not as the site of the extracellular LPL-activation function.
- Removed all generic GO:0005515 IPI rows under the protein-binding policy.
- PMID:12810715 reports that transfected human apoA-V "is poorly secreted, remains associated with the endoplasmic reticulum, and does not traffic to the Golgi" in COS-1 cells, but the Reactome FAM20C row is a generic secretory-pathway transit inference and the cached evidence does not establish endogenous APOA5 retention in the ER lumen.

## Primary evidence for the principal activities

Surface plasmon resonance measured binding of lipid-free and lipid-associated apoA-V to LRP1 and SorLA. Heparin competition and a basic-site mutant support partial overlap of the receptor- and heparin-binding surfaces. These are distinct molecular activities. [PMID:17326667](https://pubmed.ncbi.nlm.nih.gov/17326667/)

Nilsson et al. followed labeled apoA-V added to SorLA- or sortilin-expressing human cells. Imaging traced receptor-bound cargo through endosomes to the trans-Golgi network. The Golgi row describes the organelle and the new IDA records this trafficking destination. QuickGO exact GO:0005802 returned SORL1 (Q92673, PMID:24001769) as the positive trafficking comparator, and no exact match on Q6Q788, APOA4, APOA1 or APOE. GO places the trans-Golgi network under the Golgi apparatus through GO:0098791. The local GO-CAM index had no human Q6Q788 activity. [PMID:18603531](https://pubmed.ncbi.nlm.nih.gov/18603531/)

The six-hour hepatic transcript and plasma protein peaks after rat hepatectomy are an expression response. The causal human lipid-metabolism evidence comes from the LPL and receptor studies. Whether human apoA-V acts as a cellular phospholipid acceptor remains a separate question. [PMID:11577099](https://pubmed.ncbi.nlm.nih.gov/11577099/) and [PMID:18635818](https://pubmed.ncbi.nlm.nih.gov/18635818/)

Research was performed manually against the primary papers and cached records. Falcon and its Perplexity fallback were unavailable in the retained environment.

The introduction to the variant study explicitly states that “apoAV-dependent TG catabolism acts by enhancing receptor-mediated endocytosis via members of the LDL-receptor (LDLR) family.” Its experiments measured binding of variants. The separate chylomicron sensor-chip study measured particle binding and proposed facilitated uptake. Endocytosis of labeled apoA-V in receptor-expressing cells addresses a different question about the fate of the ligand. [Variant study, introduction](https://doi.org/10.1161/ATVBAHA.108.172866), [particle binding](https://pubmed.ncbi.nlm.nih.gov/17326667/) and [ligand trafficking](https://pubmed.ncbi.nlm.nih.gov/18603531/)
