# SMARCA4 notes

## Deep research

- Automated deep research was unavailable for this review: the Falcon and Perplexity backends were unavailable, and the Claude Code deep-research client was not logged in. I reviewed the cached primary references, the SMARCA4 UniProt/GOA records, ComplexPortal/Reactome snapshots, and PTHR10799 PAINT data directly.

## PTHR10799 root PAINT rows

- PTHR10799 GO:0140750 has no seed in the Snf2/BRM/BRG1 clade that contains human SMARCA4.


## Human ectoderm commitment — Qu et al., bioRxiv v1 (2026-12-30)

BRG1 immunoprecipitates from H1 cells contained JARID2 and shared PRC2 subunits (Fig. 6a–b). [source: DOI:10.64898/2026.12.24.776660 "PRC2.2 (JARID2) and PRC2 core complex (EZH2, SUZ12, EED) subunits co-purified with BRG1, while PRC2.1 subunits were largely absent"]

Reciprocal immunoprecipitation in 24-hour ectoderm confirmed association (Fig. 6c). [source: DOI:10.64898/2026.12.24.776660 "Co-IP followed by Western Blotting confirmed reciprocal interactions between JARID2 and BRG1 in hPSC-derived ectoderm cells"]

Nuclear proximity ligation supports spatial proximity in ectoderm (Fig. 6d). Neither assay establishes a binary binding interface. [source: DOI:10.64898/2026.12.24.776660 "proximity between BRG1 and JARID2, with proximity-induced puncta in the nucleus of ectoderm cells"]

The mouse embryo experiment used transient inhibitors of the complexes (Fig. 5) and cannot resolve individual subunits. [source: DOI:10.64898/2026.12.24.776660 "Transient PRC2 or BAF pharmacological inhibition in ex utero mouse embryos disrupts ectoderm commitment."]

### Which observations support a functional assignment?

Figure 6a reports BRG1 immunoprecipitation in H1 cells. The BAF group contains ARID1A, SMARCC1, SMARCA4, SMARCE1, SMARCA2, SMARCB1, SMARCD1, SMARCD2, SMARCD3 and ACTL6A. Figure 6b separately measures ACTB and the Polycomb proteins. The latter panel shows recovery of JARID2, EZH2, EED, SUZ12 and RBBP4, with little signal for AEBP2 or the PRC2.1 accessory proteins. These signals do not define a single stoichiometric complex. [source: DOI:10.64898/2026.12.24.776660 "BRG1 co-immunoprecipitation followed by mass spectrometry in H1 hPSCs. Bubble plot shows BRG1 interactors, with bubble size representing normalized spectral counts."]

The reciprocal IP and proximity ligation experiments instead used induced ectoderm. The short inhibition experiment supports a requirement for BAF ATPase activity at the end of induction. It cannot distinguish the two ATPase paralogs. [source: DOI:10.64898/2026.12.24.776660 "JARID2 recruitment to the NANOG promoter and enhancer elements was largely blocked when BAF was inhibited for 30 minutes during the ectoderm commitment window"]

Extended Data Fig. 2b also labels ARID2, SMARCB1, SMARCA5, CHRAC1, HDAC2 and LSD1 (KDM1A). Screen enrichment alone does not localize their contribution to the commitment step. The individual perturbation series in Fig. 2d–e and Extended Data Fig. 2e tests JARID2, SMARCC1 and SMARCE1. [source: DOI:10.64898/2026.12.24.776660 "This experiment entailed different CRISPRi sgRNAs than those used in Fig. 2e, thus serving as independent verification."]
