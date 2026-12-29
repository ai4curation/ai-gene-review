# TOM1 manual notes

Manual review, 2026-12-08.

Deep-research generation through the Falcon/Perplexity stack was unavailable in this checkout, so the primary curation notes are recorded here from the cached publications.

## Core evidence

- PMID:14563850 shows direct TOM1 binding to ubiquitin chains and Tollip, endogenous TOM1 association with Tollip, TOM1 binding to clathrin heavy chain, and predominantly cytoplasmic GFP-TOM1 localization.
- PMID:14613930 identifies Endofin/ZFYVE16 as a TOM1 C-terminal binding partner, shows endogenous endofin coimmunoprecipitation with TOM1, and places both proteins in EEA1-positive early endosomal compartments.
- PMID:15047686 shows TOM1 and TOM1L1 GAT-domain binding to ubiquitin and Tollip, with Tollip localized on early endosomes and recruiting TOM1 plus ubiquitinated proteins there.
- PMID:15657082 maps multiple TOM1 clathrin-heavy-chain binding determinants and shows Endofin-mediated recruitment of clathrin to early endosomes via TOM1.
- PMID:16199040 resolves the TOM1 GAT/ubiquitin interaction structurally and biochemically.
- PMID:25588840 identifies TOM1 as a direct PI5P effector and links PI5P-dependent TOM1 recruitment to delayed EGFR degradation, delayed fluid-phase bulk endocytosis, and blocked endosomal maturation.
- PMID:26320582 shows TOM1 GAT binding to Tollip TBD, ubiquitin, and PtdIns(3)P at overlapping sites.
- PMID:23023224 identifies TOM1 as a myosin VI binding partner on endosomes and demonstrates a TOM1/myosin VI requirement for endocytic-cargo delivery to autophagosomes and autophagosome-lysosome fusion.
- PMID:31371777 provides the structure of the myosin VI/TOM1 complex and shows how myosin VI can bridge TOM1 to autophagy receptors.

## Curation decisions

- Generic `GO:0005515` rows were removed as bare protein-binding annotations, including direct Tollip/ZFYVE16 rows and broad BioPlex/OpenCell/map interactions.
- The Reactome neutrophil-granule membrane rows were left `UNDECIDED`: the cached event pages do not expose TOM1 as a participant.
- The high-throughput urinary/prostate exosome rows were left `UNDECIDED` because the cached texts do not expose a TOM1 peptide or endogenous localization statement.
- The PTHR13856 root `GO:0007165` IBA was marked over-annotated for TOM1. The generated TOM1 PAINT lineage places TOM1 outside the signal-transduction seed clade, and the family review leaves that root-level assertion unresolved for PAINT curator review.
