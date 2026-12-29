---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P54253
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 24
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATXN1 (human)

## Current model (mechanistic narrative)

ATXN1 is a chromatin-associated nuclear protein that functions as a transcriptional co-regulator, and whose polyglutamine-expanded form causes the cell-autonomous, gain-of-function neurodegeneration of spinocerebellar ataxia type 1 (SCA1) [PMID:7553854, PMID:15016912]. In the nucleus ATXN1 binds DNA and represses transcription through the corepressor SMRT/HDAC3 [PMID:15016912], and assembles into complexes with the transcription factor RORα and the acetyltransferase Tip60 — the latter binding the ATXN1 AXH domain — to control Purkinje cell development and degeneration [PMID:17110330, PMID:21427130]. ATXN1 (redundantly with ATXN1L) stabilizes the transcriptional repressor Capicua (CIC), restraining the ETV4→MMP9 axis and ECM remodeling [PMID:22014525]; in disease, gain-of-function of the ATXN1–CIC complex is the primary driver of cerebellar Purkinje cell toxicity, since disrupting this interaction abolishes cerebellar pathology while loss of CIC alone does not cause ataxia [PMID:29526553]. Additional ATXN1 partners identified by unbiased proteomics (RFX1, ZBTB5, ZKSCAN1) contribute to SCA1 phenotypes beyond CIC in different cell populations [PMID:36577402]. Pathogenic ATXN1 toxicity requires nuclear localization [PMID:21900557, PMID:36577403] and phosphorylation at serine 776, which stabilizes the protein and is mediated by PKA in the cerebellum; reducing S776 phosphorylation or PKA activity lowers ATXN1 and rescues motor and survival phenotypes [PMID:19500214, PMID:29758256, PMID:33554954]. ATXN1 protein dosage is tightly controlled — post-transcriptionally by the RNA-binding protein PUM1, by miRNAs including miR760 acting on its long 5' UTR, and by RAS-MAPK-MSK1 and PAK1 signaling, all of which modulate disease severity [PMID:25768905, PMID:32763910, PMID:23719381, PMID:29860311]. Beyond the cerebellum, ATXN1 loss-of-function potentiates BACE1 β-secretase processing of APP to raise amyloid-β levels [PMID:20097758].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus, GO:0005694 chromosome
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology, R-HSA-8953854 Metabolism of RNA
- **partners:** CIC, ATXN1L, RORA, KAT5, NCOR2, HDAC3, RFX1, ZKSCAN1
- **complexes:** ATXN1-CIC complex, ATXN1-RORα-Tip60 complex, ATXN1-SMRT/HDAC3 corepressor complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | High | SCA1 transgenic mice expressing human ATXN1 with an expanded CAG repeat (polyglutamine tract) in Purkinje cells developed ataxia and Purkinje cell degeneration, establishing that expanded CAG repeats expressed in Purkinje cells are sufficient to produce neurodegeneration and that the transgene acts in a cell-autonomous gain-of-function manner. | PMID:7553854 | Cell |
| 2001 | High | Over-expression of inducible HSP70 chaperone in SCA1 mice suppressed neurodegeneration and improved motor function, indicating that protein misfolding and impaired clearance of polyglutamine-expanded ATXN1 underlie SCA1 pathogenesis and that chaperone activity can mitigate disease. | PMID:11448943 | Human molecular genetics |
| 2002 | High | Knock-in of 154 CAG repeats into the endogenous mouse Sca1 locus produced progressive neurological disorder resembling human SCA1. Mutant ataxin-1 solubility varied by brain region, being most soluble in neurons most vulnerable to degeneration (Purkinje cells), and Purkinje cells did not form aggregates until advanced disease stages, indicating that inability to sequester mutant protein into aggregates correlates with neuronal vulnerability. | PMID:12086639 | Neuron |
| 2004 | High | ATXN1 interacts with the transcriptional corepressor SMRT (and its Drosophila cognate SMRTER) and with histone deacetylase 3; ATXN1 binds chromosomes and mediates transcriptional repression when tethered to DNA. In Drosophila, mutant ATXN1 aggregates sequester SMRTER, and the neurodegenerative eye phenotype caused by mutant ATXN1 is enhanced by Smrter mutation and suppressed by Smrter duplication, placing ATXN1 in a corepressor-dependent transcriptional pathway. | PMID:15016912 | Proceedings of the National Academy of Sciences of the United States of America |
| 2006 | High | RORα, a transcription factor critical for cerebellar development, is destabilized in SCA1 mice expressing mutant ATXN1. A complex containing ATXN1, RORα, and the acetyltransferase Tip60 was identified. Partial loss of RORα enhanced mutant ATXN1 pathogenicity. Delayed postnatal expression of mutant ATXN1 (after cerebellar development) substantially reduced disease severity, linking RORα-mediated Purkinje cell development to SCA1 pathogenesis. | PMID:17110330 | Cell |
| 2008 | Medium | miR-19, miR-101, and miR-130 co-regulate ATXN1 protein levels post-transcriptionally; inhibition of these miRNAs enhanced cytotoxicity of polyglutamine-expanded ATXN1 in human cells, establishing miRNA-mediated dosage control of ATXN1 as a modulator of SCA1 pathogenesis. | PMID:18758459 | Nature neuroscience |
| 2009 | High | Phosphorylation of ATXN1 at serine 776 (S776) stabilizes ATXN1 in Purkinje cells. Cyclic AMP-dependent protein kinase (PKA), not Akt, is the active kinase responsible for S776 phosphorylation in the cerebellum, as shown by immunodepletion and pharmacological inhibition of PKA decreasing S776 phosphorylation in cerebellar extracts, while Akt inhibition had no effect. | PMID:19500214 | Journal of neurochemistry |
| 2010 | High | ATXN1 loss-of-function increases amyloid beta (Aβ40 and Aβ42) levels by potentiating β-secretase (BACE1) cleavage of APP in human neuronal cells and mouse primary cortical neurons; conversely, ATXN1 overexpression decreased Aβ levels. This was rescued by concurrent ATXN1 overexpression, establishing ATXN1 as a regulator of APP β-secretase processing. | PMID:20097758 | The Journal of biological chemistry |
| 2011 | High | ATXN1 and ATXN1L form complexes with the transcriptional repressor Capicua (CIC). Loss of ATXN1L destabilizes CIC, leading to de-repression of ETV4, an activator of matrix metalloproteinase (MMP) genes, causing MMP9 overexpression. Atxn1L−/− mice have lung alveolarization defects and other developmental abnormalities, and Atxn1−/−;Atxn1L−/− double knockouts show more severe phenotypes, demonstrating functional redundancy and a role for ATXN1/ATXN1L-CIC complexes in ECM remodeling. | PMID:22014525 | Developmental cell |
| 2011 | High | ATXN1 and Tip60 interact directly via the AXH domain of ATXN1. The phospho-mimicking S776D mutation increases ATXN1's interaction with Tip60. Partial loss of Tip60 (Tip60+/−) in SCA1 mice increased RORα and RORα-mediated gene expression and delayed cerebellar degeneration during mid-stage disease, demonstrating a functional role for the ATXN1-Tip60-RORα complex in SCA1 pathogenesis. | PMID:21427130 | Human molecular genetics |
| 2011 | High | In SCA1 ATXN1[82Q] mice, there is a marked reduction in Purkinje cell responsiveness to climbing fiber (CF) activation and a decrement in CF extension on Purkinje cell dendrites. These CF-PC synaptic transmission deficits required nuclear localization of pathogenic ATXN1[82Q] and were absent with loss of endogenous Atxn1 alone, establishing that nuclear ATXN1[82Q] preferentially disrupts the CF-PC circuit before cell death. | PMID:21900557 | The Journal of neuroscience : the official journal of the Society for Neuroscience |
| 2012 | Medium | Phosphorylation of ATXN1 at S776 regulates its interaction with cellular proteins and modulates its toxicity. The S776 phosphorylation site mediates interactions underlying SCA1 pathology, and polyglutamine expansion exaggerates ATXN1's native function through S776-dependent mechanisms. | PMID:22531670 | Progress in neurobiology |
| 2013 | High | Downregulation of components of the RAS-MAPK-MSK1 pathway decreases ATXN1 levels and suppresses neurodegeneration in Drosophila and mice, as identified by parallel cell-based and Drosophila genetic screens. Pharmacological inhibition of pathway components also decreased ATXN1 levels in vivo, establishing RAS-MAPK-MSK1 signaling as a regulator of ATXN1 protein levels. | PMID:23719381 | Nature |
| 2015 | High | The RNA-binding protein PUMILIO1 (PUM1) directly regulates ATXN1 mRNA levels post-transcriptionally. Loss of Pum1 caused SCA1-like neurodegeneration primarily by increasing Ataxin-1 levels. Breeding Pum1+/− mice to SCA1 mice exacerbated disease, while breeding to Atxn1+/− mice (reducing Ataxin-1 levels) largely rescued the Pum1+/− phenotype, establishing PUM1 as a post-transcriptional regulator of ATXN1. | PMID:25768905 | Cell |
| 2018 | High | The ATXN1-CIC complex is the primary driver of cerebellar toxicity in SCA1 through a gain-of-function mechanism. Disruption of the ATXN1-CIC interaction in vivo specifically abolishes cerebellar pathology, while loss of CIC alone in the cerebellum does not cause ataxia or Purkinje cell degeneration, demonstrating that gain-of-function of the ATXN1-CIC complex (not loss of CIC) drives cerebellar disease. | PMID:29526553 | Neuron |
| 2018 | High | PKA (protein kinase A) is a biologically important kinase for ATXN1-S776 phosphorylation in cerebellar Purkinje cells. Genetic reduction of the PKA catalytic subunit Cα in ATXN1[82Q] mice resulted in enhanced ATXN1 degradation and improved cerebellar-dependent motor performance. Pharmacological S776 phosphorylation inhibition in SCA1 patient iPSC-derived neurons decreased ATXN1 levels. | PMID:29758256 | Neurobiology of disease |
| 2018 | High | PAK1 (p21-activated kinase 1) regulates ATXN1 protein levels through a pathway independent of S776 phosphorylation. Loss-of-function of PAK1/Pak3 in Drosophila and knockdown of PAK1 in mammalian cells reduced ATXN1 levels and improved disease pathology. Pharmacological PAK inhibition also decreased ATXN1 levels in a mouse model of SCA1. Combined inhibition of PAK and MSK1 produced additive reductions in ATXN1 levels. | PMID:29860311 | Human molecular genetics |
| 2020 | Medium | ATXN1 reduces the nucleocytoplasmic ratio of TDP-43 and enhances ALS phenotypes in Drosophila, as demonstrated by functional experiments linking intermediate ATXN1 polyglutamine repeat expansions to ALS pathophysiology. | PMID:32954321 | Brain communications |
| 2020 | High | miR760 binds a conserved site in ATXN1's unusually long 5' UTR to negatively regulate ATXN1 expression via RNA degradation and translational inhibition. AAV-mediated delivery of miR760 to the cerebellum reduced ATXN1 levels in vivo and mitigated motor coordination deficits in a mouse model of SCA1. | PMID:32763910 | Genes & development |
| 2021 | High | Abolishing S776 phosphorylation specifically on polyQ-expanded ATXN1 in SCA1 knock-in mice reduces ATXN1 throughout the brain and rescues cerebellar motor incoordination, respiratory function, and extends survival. Disrupting S776 phosphorylation on both WT and expanded ATXN1 alleles attenuated the rescue, demonstrating a protective role of WT allele phosphorylation and allele-specific toxicity. | PMID:33554954 | JCI insight |
| 2022 | High | Nuclear localization of mutant ATXN1 is required for a broad spectrum of SCA1-like disease phenotypes including motor dysfunction, cognitive deficits, and premature lethality, as demonstrated by CRISPR-Cas9 introduction of a K772T amino acid change in the nuclear localization sequence of expanded ATXN1. RNA-seq revealed that transcriptomic aspects of SCA1 pathogenesis differ between brain regions. | PMID:36577403 | Neuron |
| 2022 | High | Beyond CIC, ATXN1 interacts with additional nuclear transcription factors RFX1, ZBTB5, and ZKSCAN1 (identified by unbiased proteomics). Disrupting the ATXN1-CIC interaction globally in Atxn1154Q/2Q knock-in mice normalized CIC binding genome-wide but only partially corrected transcriptional and behavioral phenotypes, demonstrating that multiple interactors contribute to SCA1 pathogenesis in different cell populations. | PMID:36577402 | Neuron |
| 2021 | Medium | ATXN1 loss-of-function regulates B cell receptor (BCR) signaling in B-1a cells. Atxn1-null mice exhibit increased B cell proliferation and expansion of B-1a cells. Transcriptomic profiling of Atxn1-null B-1a cells showed that ATXN1 regulates immunoglobulin gene transcription and signaling through the BCR in this B cell subpopulation. | PMID:33478569 | Molecular brain |
| 2023 | High | Molecular layer interneurons (MLINs) become prematurely hyperexcitable in SCA1 mice, displaying elevated parvalbumin, higher excitatory-to-inhibitory synaptic density, and more synaptic connections on Purkinje neurons (PNs). Chemogenetic inhibition of hyperexcitable MLINs normalized parvalbumin expression, restored calcium signaling in SCA1 PNs, delayed PN degeneration, and ameliorated motor deficits, establishing a circuit-level mechanism upstream of PN death in SCA1. | PMID:37321222 | Neuron |

## Citations

- PMID:11448943
- PMID:12086639
- PMID:15016912
- PMID:17110330
- PMID:18758459
- PMID:19500214
- PMID:20097758
- PMID:21427130
- PMID:21900557
- PMID:22014525
- PMID:22531670
- PMID:23719381
- PMID:25768905
- PMID:29526553
- PMID:29758256
- PMID:29860311
- PMID:32763910
- PMID:32954321
- PMID:33478569
- PMID:33554954
- PMID:36577402
- PMID:36577403
- PMID:37321222
- PMID:7553854
