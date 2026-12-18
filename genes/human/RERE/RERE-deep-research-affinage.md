---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/RERE
affinage_run_date: 2026-06-10T06:43:36
uniprot_accession: Q9P2R6
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 12
citation_count: 11
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for RERE (human)

## Current model (mechanistic narrative)

RERE (Atrophin2) is a nuclear transcriptional co-regulator that integrates multiple developmental signaling pathways during organogenesis [PMID:20164929, PMID:23451234]. It positively regulates retinoic acid signaling by assembling a complex with Nr2f2, p300, and a retinoic acid receptor that is recruited to retinoic acid response elements of target gene promoters; loss of Rere phenocopies retinoic acid deficiency in vivo and disrupts development of the eye, brain, inner ear, heart, and kidney [PMID:20164929, PMID:23451234]. Beyond retinoic acid signaling, RERE co-operates with the NICD/CBF1 complex to stabilize NICD and activate Notch target genes in neural progenitors [PMID:28144959], positively regulates the Gata4 promoter and drives endothelial-to-mesenchymal transition in cardiac AV cushion development [PMID:30061196], and acts as a negative regulator of SHH signaling, where hypomorphic human variants fail to repress SHH and cause optic fissure closure defects rescuable by SHH pathway inhibition [PMID:36576487]. In specific tissues RERE supports cell survival and proliferation: it is required for Purkinje cell maturation and SHH-driven granule cell precursor proliferation in the cerebellum [PMID:24466353], for survival of retinal ganglion cells [PMID:33742727], and for proliferation of palatal mesenchyme, with its loss causing cleft palate [PMID:33772547]. RERE localizes to PML nuclear bodies where its overexpression recruits BAX and induces caspase-dependent apoptosis [PMID:11331249], and it also acts at the Grin2a promoter together with RARB and RXRA, with RERE overexpression impairing neurogenesis and excitatory synaptic transmission [PMID:41580391].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-74160 Gene expression (Transcription), R-HSA-5357801 Programmed Cell Death
- **partners:** NR2F2, EP300, RBPJ, GATA4, RARB, RXRA, HDAC1, BAX
- **complexes:** Nr2f2/p300/RAR retinoic acid co-activator complex, NICD/CBF1 Notch activating complex, RERE HDAC1/2 complex (WHHERE)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | RERE (Atrophin2) forms a protein complex with Nr2f2, p300 (Ep300), and a retinoic acid receptor that is recruited to the retinoic acid regulatory element (RARE) of retinoic acid target gene promoters (e.g., Rarb), thereby positively regulating retinoic acid-dependent transcription. Knockdown of Nr2f2 and/or Rere decreases retinoic acid signaling, and loss of Rere in mice leads to asymmetrical somite formation analogous to retinoic acid deficiency. | PMID:20164929 | Nature |
| 2001 | Medium | RERE protein localizes predominantly to the nucleus, where it co-localizes with promyelocytic leukemia (PML) protein at PML oncogenic domains (PODs). Overexpression of RERE recruits a fraction of the pro-apoptotic protein BAX to PODs and induces caspase-dependent apoptosis. | PMID:11331249 | Cell growth & differentiation |
| 2017 | Medium | RERE co-immunoprecipitates with CBF1 (RBPjκ) and the Notch intracellular domain (NICD), and is recruited to nuclear foci formed by overexpressed NICD1. RERE is required for NICD-mediated activation of Notch target genes (Hes genes) and promotes NICD stability, thereby facilitating assembly of the NICD/CBF1 transcriptional activating complex in vertebrate neural progenitors. | PMID:28144959 | Journal of neurochemistry |
| 2018 | High | RERE co-localizes with GATA4 in the endocardium of the atrioventricular (AV) canal and positively regulates transcription from the Gata4 promoter. RERE deficiency leads to reduced GATA4 levels in the AV canal, decreased epithelial-to-mesenchymal transition (EMT) and mesenchymal cell proliferation in AV endocardial cushions, and ventricular septal defects (VSDs). Genetic interaction between Rere and Gata4 in CHD development was demonstrated by in vivo epistasis. Tissue-specific ablation of Rere in the endocardium (Wnt1-Cre) recapitulates EMT defects and VSDs but does not reduce GATA4 expression, indicating a cell-autonomous RERE function in EMT independent of GATA4. | PMID:30061196 | Disease models & mechanisms |
| 2014 | Medium | RERE deficiency in mice leads to delayed maturation and migration of Purkinje cells during prenatal cerebellar development, reduced sonic hedgehog (SHH) secretion from Purkinje cells, and consequently reduced granule cell precursor (GCP) proliferation. Postnatally, RERE loss causes incomplete cerebellar lobule formation and decreased Purkinje cell dendritic branching. | PMID:24466353 | PloS one |
| 2013 | Medium | An allelic series of RERE-deficient mice (null om allele and hypomorphic eyes3 allele) demonstrates that RERE is required for development of the eye, brain, inner ear, heart, and kidney. RERE functions as a positive regulator of retinoic acid signaling in vivo across multiple organ systems. | PMID:23451234 | PloS one |
| 2021 | Medium | RERE is expressed in retinal ganglion cells (RGCs), lens epithelium, and ciliary body embryonically, and expands to the outer and inner nuclear layers postnatally. RERE deficiency causes progressive apoptosis of retinal cells in the ganglion cell layer starting at E17.5, loss of RGCs, and optic nerve atrophy. | PMID:33742727 | Developmental dynamics |
| 2021 | Medium | RERE deficiency in cranial neural crest (CNC) cells, mediated by Wnt1-Cre conditional ablation, leads to delayed elevation of palatal shelves, reduced proliferation of palatal mesenchymal cells, and cleft palate. RERE is broadly expressed in the palate during mouse embryonic development. | PMID:33772547 | Human molecular genetics |
| 2023 | Medium | RERE negatively regulates Sonic hedgehog (SHH) signaling, and loss of RERE function in zebrafish rerea (babyface) mutants causes expansion of the optic stalk domain and optic fissure closure defects (coloboma). NEDBEH-associated human RERE variants function as hypomorphs in their ability to repress SHH signaling and some exhibit abnormal nuclear localization. Pharmacological inhibition of SHH signaling with HPI-1 rescues coloboma in rerea mutants. | PMID:36576487 | Developmental dynamics |
| 2023 | Low | A CRISPR/Cas9-introduced RERE frameshift variant in human cells leads to downregulation of the SHH signaling pathway and upregulation of the Hippo pathway, as well as decreased expression of ASD-associated genes (CNTNAP2, STX1A, FARP2, GPC1) and alterations in HDAC1 and HDAC2 (members of the WHHERE complex). The mutant RERE protein shows altered subcellular localization by immunofluorescence. | PMID:38018232 | Clinical genetics |
| 2026 | Medium | RERE interacts with RARB and RXRA at the Grin2a promoter to regulate expression of the schizophrenia risk gene Grin2a (encoding an NMDAR subunit). Risk alleles at intronic variants rs159961 and rs301792 increase enhancer activity by altering REST and POLR2A binding, leading to RERE upregulation. RERE overexpression impairs neurogenesis, alters dendritic spine density and dendritic complexity, and impairs excitatory synaptic transmission. | PMID:41580391 | Nature communications |
| 2025 | Low | RERE is identified as a component of a sixth unique HDAC1/2-containing multiprotein complex (named RERE complex, alongside SIN3, NuRD, CoREST, MIDAC, and MIER) by co-immunoprecipitation of HDAC1-Flag followed by mass spectrometry in mouse embryonic stem cells. | — | bioRxiv (preprint) |

## Citations

- PMID:11331249
- PMID:20164929
- PMID:23451234
- PMID:24466353
- PMID:28144959
- PMID:30061196
- PMID:33742727
- PMID:33772547
- PMID:36576487
- PMID:38018232
- PMID:41580391
