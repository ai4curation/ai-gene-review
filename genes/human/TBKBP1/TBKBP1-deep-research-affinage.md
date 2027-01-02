---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TBKBP1
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: A7MCY6
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 14
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TBKBP1 (human)

## Current model (mechanistic narrative)

TBKBP1 (SINTBAD/ProSAPiP2) is a multifunctional adaptor that organizes TBK1-centered signaling complexes across innate immunity, selective autophagy, growth-factor-driven oncogenesis, and synaptic architecture [PMID:21931631, PMID:31792381, PMID:31258038]. It binds TBK1 directly through the kinase's C-terminal coiled-coil 2 region, where it competes with the related adaptors TANK and NAP1/AZI2 to form mutually exclusive, differentially localized complexes [PMID:21931631, PMID:23286385]. In growth-factor signaling, TBKBP1 functions as a scaffold that recruits TBK1 to PKCθ via CARD10, enabling PKCθ-mediated phosphorylation of TBK1 at Ser716; this step drives TBK1 activation, mTORC1 activation, glycolysis, PD-L1 induction, and tumourigenesis, and conditional deletion of TBKBP1 in lung epithelium suppresses lung cancer in vivo [PMID:31792381]. In selective autophagy, TBKBP1 partners with AZI2/NAP1 and the FIP200/RB1CC1-containing ULK complex, bridged by the cargo receptor CALCOCO2/NDP52, to recruit autophagy-initiating machinery to cargo [PMID:31258038], and it assembles into stress-induced cytosolic SINT-speckles whose formation supports TBK1 phosphorylation and is controlled by KAT2A, ULK1/2, and chaperones [PMID:31442668]. TBKBP1 also promotes IL-15-induced autophagy and survival in NKT/NK cells by antagonizing mTORC1 inhibition of ULK1 [PMID:30022064]. Beyond TBK1 signaling, TBKBP1 binds the PDZ domain of ProSAP2/Shank3 and interacts with actin in the postsynaptic density, linking PSD components to the cytoskeleton [PMID:19481056].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0008092 cytoskeletal protein binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005829 cytosol, GO:0005886 plasma membrane, GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-9612973 Autophagy, R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** TBK1, AZI2, CALCOCO2, RB1CC1, CARD10, SHANK3, PRKCQ, ULK1
- **complexes:** ULK complex (FIP200/RB1CC1-AZI2-CALCOCO2-TBKBP1), TBK1 adaptor complex, SINT-speckles, postsynaptic density

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | TBKBP1 (SINTBAD) competes with TANK and NAP1 for binding to TBK1, with the binding site for all three adaptors mapped to the C-terminal coiled-coil 2 region of TBK1; the three adaptors form mutually exclusive complexes with TBK1/IKK-i and reside in different subcellular locations. | PMID:21931631 | PloS one |
| 2019 | High | TBKBP1 recruits TBK1 to protein kinase C-theta (PKCθ) via the scaffold protein CARD10, enabling PKCθ to phosphorylate TBK1 at Ser716; this phosphorylation is required for TBK1 activation by growth factors but not by innate immune stimuli. The TBK1-TBKBP1 axis mediates mTORC1 activation, oncogenesis, PD-L1 induction, and glycolysis stimulation. Conditional deletion of either TBK1 or TBKBP1 in lung epithelial cells inhibits tumourigenesis in a mouse lung cancer model. | PMID:31792381 | Nature cell biology |
| 2018 | High | TBKBP1 facilitates IL-15-induced autophagy in NKT cells by antagonizing mTORC1 inhibitory action on the autophagy-initiating kinase ULK1, via recruitment of an mTORC1-opposing phosphatase to ULK1. Tbkbp1 deficiency impairs autophagy, causes mitochondrial dysfunction, aberrant ROS production, defective Bcl2 expression and reduced NKT (and NK) cell survival, resulting in profound NKT cell deficiency in vivo. | PMID:30022064 | Nature communications |
| 2019 | Medium | TBKBP1/SINTBAD forms a trimer with RB1CC1/FIP200 (ULK complex) and AZI2/NAP1 (TBK1 complex) bridged by the cargo receptor CALCOCO2/NDP52, thereby recruiting the upstream autophagy-initiating machinery to cargo-determined locations to initiate selective autophagy. | PMID:31258038 | Autophagy |
| 2019 | Medium | TBKBP1/SINTBAD is incorporated into stress-induced cytosolic membraneless organelles termed SINT-speckles; deletion of SINTBAD together with AZI2 impairs TBK1 phosphorylation, and SINT-speckle formation is controlled positively by acetyltransferase KAT2A (GCN5) and negatively by ULK1/2 kinases and heat-shock chaperones. | PMID:31442668 | iScience |
| 2013 | Medium | TBKBP1 physically interacts with TBK1, demonstrated by tandem affinity purification from HEK-293T cell lysates, placing it as a direct binding partner in the TBK1 molecular complex alongside NAP1 and TANK. | PMID:23286385 | Current eye research |
| 2013 | Medium | AZI2 (NAP1), but not TBKBP1, is critical for GM-CSF-induced differentiation of conventional dendritic cells from bone marrow; neither AZI2 nor TBKBP1 is required for type I IFN production in response to viral infection in mice. | PMID:23610142 | Journal of immunology |
| 2024 | Medium | TBKBP1/SINTBAD is recruited to damaged mitochondria during Parkin-mediated mitophagy but, unlike AZI2/NAP1, does not significantly impact NDP52-driven mitophagy; AZI2 (not TBKBP1) is the TBK1 adaptor required for NDP52-driven mitophagy. | PMID:39276928 | The Journal of biological chemistry |
| 2025 | Medium | TBK1 sustains the abundance and phosphorylation of its interacting adaptor proteins including TBKBP1/SINTBAD in human iPSC-derived neurons; loss of TBK1 reduces TBKBP1 levels and phosphorylation state as measured by global quantitative proteomics and phospho-proteomics. | PMID:41171761 | Cell reports |
| 2009 | Medium | ProSAPiP2 (TBKBP1) binds to the PDZ domain of ProSAP2/Shank3, localizes to dendrites and spines, is enriched in the postsynaptic density (PSD), and interacts with actin, suggesting a role in linking PSD molecules to the actin cytoskeleton. | PMID:19481056 | Biochemical and biophysical research communications |
| 2024 | Medium | TBKBP1 overexpression in CMV-specific CD8+ T cells enhances TBK1 phosphorylation upon stimulation and significantly improves virus neutralization capacity; TBKBP1 demethylation correlates with higher TBKBP1 mRNA and protein expression in terminal effector CD8+ T cells. | PMID:39325839 | PLoS pathogens |
| 2024 | Medium | The MCV viral protein MC089 physically interacts with TBKBP1 (along with IKKε and NAP1) to inhibit IRF3 activation, specifically suppressing immunostimulatory nucleic acid-induced serine 396 phosphorylation of IRF3 without affecting serine 386 phosphorylation. | PMID:39167082 | The Journal of general virology |
| 2026 | Low | TBKBP1 promotes capecitabine resistance in triple-negative breast cancer by negatively regulating the type I interferon pathway through autophagy-mediated protein degradation of TBK1. | PMID:41606294 | Oncogene |
| 2024 | Low | CALCOCO2/NDP52-mediated inhibition of hepatitis B virus does not require the RB1CC1-CALCOCO2-TBKBP1-AZI2 complex; CALCOCO2 mutants abolishing this complex formation maintain antiviral activity against HBV through a RAB9-dependent lysosomal degradation pathway. | PMID:38752371 | Autophagy |

## Citations

- PMID:19481056
- PMID:21931631
- PMID:23286385
- PMID:23610142
- PMID:30022064
- PMID:31258038
- PMID:31442668
- PMID:31792381
- PMID:38752371
- PMID:39167082
- PMID:39276928
- PMID:39325839
- PMID:41171761
- PMID:41606294
