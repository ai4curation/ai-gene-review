# Aedes aegypti ferritin light chain 1

Q6Y8E8 is the 221-residue LCH clone AAO41698.1 (AY171561). UniProt maps it to AAEL007383. The ovarian proteomics study distinguished that locus from AAEL002158. “We anticipated identifying the HCH (AaeL_AAEL007385) and LCH1 (AaeL_AAEL007383) ferritin subunits; surprisingly, we also found a second ferritin light chain homologue (LCH2, AaeL_AAEL002158) expressed at both development stages PBM.” [PMID:35303100](https://pubmed.ncbi.nlm.nih.gov/35303100/)

## Iron storage and subunit identity

The original Aedes study found coordinated expression of the cloned chains. “mRNA levels for both LCH- and HCH-genes increase with iron, H2O2 and hemin treatment, and the temporal expression of the genes is very similar.” [PMID:12950250](https://pubmed.ncbi.nlm.nih.gov/12950250/)

Larval cell fractionation supports shell membership. “Cytoplasmic ferritin is maximal at low levels of iron, consists of both the light chain (LCH) and heavy chain (HCH) subunits and reflects cytoplasmic iron levels.” The relative light-chain contribution depends on the pool. “Secreted ferritin increases in direct linear relationship to iron dose and consists primarily of HCH subunits.” [PMID:16503479](https://pubmed.ncbi.nlm.nih.gov/16503479/)

Iron tracing measured transport by the assembled particle. “We demonstrate by (59)Fe pulse-chase experiments that cultured A. aegypti larval CCL-125 cells take up iron from culture media and store it in ferritin found mainly in the membrane fraction and secrete iron-loaded ferritin.” [PMID:19168145](https://pubmed.ncbi.nlm.nih.gov/19168145/)

The moth structure distinguishes the binding site observed on the heavy chain from a proposed role for the light-chain pore. “The H chain contains a ferroxidase active site resembling that of vertebrate H chains with an endogenous, bound iron atom.” “Instead, a possible nucleation site is observed at the L chain 3-fold pore.” The two PIRSR contacts on Q6Y8E8 specify an Fe cation without an oxidation state. The separate PROSITE caution does not identify the affected residue. [PMID:15896348](https://pubmed.ncbi.nlm.nih.gov/15896348/) · [Q6Y8E8 features](LCH-uniprot.txt)

Both valence-specific rows now propose iron ion binding (GO:0005506). The two Fe-cation features predict contacts on Q6Y8E8 itself, so the replacement keeps the imported enables relation. The light-chain PAINT seed for ferrous binding is Drosophila Fer2LCH (FBgn0015221, Q9VA83). FBgn0015222 is Fer1HCH. Human FTL has an exact lineage from PTN000153092 and its homopolymers can incorporate iron. “Functional studies underscored the importance of the mutant C-terminal sequence in iron-induced precipitation and revealed iron mishandling by soluble mutant FTL homopolymers in that only wild type incorporated iron when in direct competition in solution with mutant ferritin.” [PMID:19923220](https://pubmed.ncbi.nlm.nih.gov/19923220/). The mosquito evidence supports a predicted iron contact, leaving the bound oxidation state open.

## Location

The Aedes ovary study distinguished the two light chains. “Timing post-blood feeding influences the location and distribution of the ferritin heavy-chain homolog, light-chain homolog 1, and light-chain homolog 2 in ovaries.” The LCH1 immunogen reported in Methods matches Q6Y8E8 residues 194–207. This can be checked by removing whitespace from the sequence after the UniProt SQ line and looking up the Methods epitope in that sequence. [PMID:31606748](https://pubmed.ncbi.nlm.nih.gov/31606748/) · [Q6Y8E8 sequence](LCH-uniprot.txt)

Figure 5 of the Aedes CCL-125 microscopy study distinguishes Golgi and lysosomal pools of endogenous light chain using an antiserum against the same part of Q6Y8E8. “Iron entry into CCL-125 cells increases HCH and LCH coalescence with the Golgi compared with lysosomes.” “HCH co-localization with lysosomal vesicles appears reduced (closed arrows) in cells treated with FAC relative to those treated with 100 μM FAC/DFO, while LCH lysosomal association appears similar for both treatment groups (closed arrows; Fig. 5).” The marker experiment resolves an organelle pool. It does not distinguish transit from residence or assign an iron-loading reaction to either location. “However, where iron loading occurs is unknown.” [PMID:26078302](https://pubmed.ncbi.nlm.nih.gov/26078302/)

The predicted signal peptide is consistent with the secretory pathway. The secreted pool was dominated by heavy chain, and the radiotracer identified iron-loaded particles. Neither measurement distinguishes extracellular LCH1 from LCH2. The membrane fraction likewise does not establish membrane attachment by LCH1. “We demonstrate by (59)Fe pulse-chase experiments that cultured A. aegypti larval CCL-125 cells take up iron from culture media and store it in ferritin found mainly in the membrane fraction and secrete iron-loaded ferritin.” [PMID:19168145](https://pubmed.ncbi.nlm.nih.gov/19168145/). These results support retaining the two microscopy-based organelle locations.

## Candidate PAINT request

Q6Y8E8 has five electronic source rows and no IBA. In the release 19 tree for PTHR11431, looking up UniProtKB:Q6Y8E8 with PantherRelease.tree(...).find_leaf returns no leaf. PTN000153331 identifies Anopheles light chain AGAP002464 (A0ND34). Its ancestry includes PTN000153092, where the PAINT table records gains for cytoplasm and both oxidation-state binding terms. Check placement of Aedes LCH1 if the taxon enters the reference set. Review the oxidation-state transfers separately because ferritin family members occupy different positions in the shell. [PTHR11431 gains](../../../interpro/panther/PTHR11431/PTHR11431-paint.tsv)

## Search and comparator checks

Manual literature review covered Aedes ferritin, LCH1, AAEL007383, light-chain composition, mammalian and insect ferritin, iron binding, secretion and organelle localization. The Falcon and Perplexity providers were unavailable. The evidence above comes from the primary papers.

QuickGO exact-term queries on 27 December 2026 used fly Fer2LCH Q9VA83, human FTL P02792 and human FTH1 P02794. GO:0070288 ferritin complex occurs on both light chains by IDA. GO:0005794 Golgi apparatus occurs on Fer2LCH by IDA. GO:0005764 lysosome occurs on FTH1 by EXP, with no exact hit for either light-chain comparator. The two mosquito locations are supported by direct imaging.

GO:0070288 falls under protein-containing complex. GO:0005794 and GO:0005764 are distinct organelles under cytoplasm. The generic imported location does not entail either one. None of the five source rows encodes particle membership. The repository GO-CAM index has no entry for Q6Y8E8, AAEL007383 or the other UniProt record for that locus.
