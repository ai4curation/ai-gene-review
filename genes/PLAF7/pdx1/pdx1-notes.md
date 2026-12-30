# Pdx1 in Plasmodium falciparum 3D7

C6KT50 is Pdx1 (PF3D7_0621200, PFF1025c). The vitamin B6 module names it as the PdxS-type synthase. [UniProt record](pdx1-uniprot.txt) · [Vitamin B6 module](../../../modules/vitamin_b6_plp_metabolism.yaml)

## Reaction and assembly

Gengenbacher et al. distinguished the two active sites using recombinant parasite proteins. “Here we present an in-depth characterization of the respective orthologs from the malaria parasite, Plasmodium falciparum.” “Recombinant Pdx1 and Pdx2 form a complex that functions as a glutamine amidotransferase with Pdx2 as the glutaminase and Pdx1 as pyridoxal-5 '-phosphate synthase domain.” Their Figure 2 separates the glutamine-dependent reaction from PLP synthesis by Pdx1 supplied with ammonium. “When glutamine is used as the nitrogen donor (Fig. 2C), the activity of Pdx1 was found to be dependent on the presence of Pdx2 under all conditions. In the absence of Pdx2, however, ammonium sulfate can substitute for glutamine in the presence of either pentose sugar (Fig. 2D).” [PMID:16339145, Figure 2C–D](https://doi.org/10.1074/jbc.M508696200)

Wrenger et al. found that the parasite proteins supplied vitamin B6 in yeast. “An involvement of PfPdx1 and PfPdx2 in the de novo synthesis of vitamin B6 was shown by complementation of pyridoxine auxotroph yeast cells.” Complementation establishes vitamin provision. The purified enzyme's product identifies which vitamer it synthesizes. [PMID:15590634](https://pubmed.ncbi.nlm.nih.gov/15590634/) · [PMID:16339145](https://pubmed.ncbi.nlm.nih.gov/16339145/)

Derrer et al. linked assembly to catalysis. “PLP formation is the only function that is conferred to the enzyme by the C-terminus acting in trans, explaining the cooperative nature of the complex.” The IntAct records for this paper list C6KT50 on both sides of the interaction. This supports the Pdx1 self-binding annotation. [PMID:20837012](https://pubmed.ncbi.nlm.nih.gov/20837012/) · [IntAct entries for the paper](https://www.ebi.ac.uk/intact/ws/interaction/findInteractions/20837012)

## Cytosol and the singlet-oxygen annotation

The source for the cytosol TAS proposed localization from the protein sequences. “This revealed that the Plasmodium proteins possess neither a mitochondrial nor an apicoplastidial targeting sequence, proposing a cytosolic localization of Pdx1, Pdx2, and PdxK.” An independent study fractionated infected cells and detected the parasite proteins in cytosol. “A mixed stage parasite culture was fractionated into infected erythrocyte (iRBC) and parasite (Para), membrane/organelle (M), and cytosol (C) fraction to analyze the cellular distribution of Pdx1 and -2 in the parasites. Both proteins were exclusively detected in the parasite cytosol (Fig. 1B).” The review points to the Results passages for full-text verification. [PMID:15590634, Results](https://doi.org/10.1074/jbc.M412475200) · [PMID:16339145, Figure 1B](https://doi.org/10.1074/jbc.M508696200)

The singlet-oxygen IDA rests on an RNA measurement. “Incubation of the parasites with methylene blue revealed by Northern blot analysis an elevated transcriptional level of pdx1 and pdx2, suggesting a participation of these proteins in the defenses against singlet oxygen.” This leaves the contribution of Pdx1 protein to the response unresolved. [PMID:15590634](https://pubmed.ncbi.nlm.nih.gov/15590634/)

## PANTHER and the product assignment

The 3D7 protein lies at PTN001274556 in PTHR31829:SF0. Four IBA rows descend from PTN000782634. The cytosol seeds cluster in plants, while the PLP biosynthesis and amine-lyase seeds each span the two root branches. The four pyridoxine seeds cluster in fungi. The yeast SNZ1 review also recommends a product correction. The candidate PAINT request is to revisit the free-pyridoxine transfer to C6KT50 in light of the direct PLP assay and the separate PLP-process IBD. [Recipient tree](pdx1-phylo.yaml) · [PTHR31829 review](../../../interpro/panther/PTHR31829/PTHR31829-review.yaml) · [Yeast SNZ1 review](../../yeast/SNZ1/SNZ1-ai-review.yaml)

The two GeneDB ISS rows name the chromosome survey and have empty WITH/FROM fields. Hall et al. include chromosome 6 and describe how the assignments were made. “During annotation, we assign Gene Ontology terms to the predicted gene products, and observe clustering of some malaria-specific terms to specific chromosomes.” The later biochemical work resolves the product. [PMID:12368867](https://pubmed.ncbi.nlm.nih.gov/12368867/) · [PMID:16339145](https://pubmed.ncbi.nlm.nih.gov/16339145/)
