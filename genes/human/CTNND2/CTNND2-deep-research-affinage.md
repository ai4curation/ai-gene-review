---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CTNND2
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q9UQB3
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 15
citation_count: 14
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CTNND2 (human)

## Current model (mechanistic narrative)

CTNND2 (delta-catenin/NPRAP) is a brain-enriched armadillo-repeat catenin that organizes excitatory synapses and shapes neuronal morphogenesis during cortical development [PMID:39352808, PMID:29127138]. At the synapse it is a major partner of SRGAP2, where it slows synaptic maturation, supports adult synapse maintenance, and is required for retention of SYNGAP1; the human-specific protein SRGAP2C enhances its synaptic accumulation, tying CTNND2 to synaptic neoteny [PMID:39352808]. It anchors AMPA receptors at excitatory synapses to regulate glutamatergic activity, and supports postsynaptic spine density and actin polymerization through an mTORC2 (Rictor) axis [PMID:34455763]. Beyond the synapse, CTNND2 was first identified as a constituent of N-cadherin–based adhering junctions in the retina, associating with alpha-/beta-catenin, p120, and other junctional proteins [PMID:10413599]. It directly binds and stimulates sphingosine kinase 1 (SPHK1) via its seventh-to-tenth armadillo repeats to drive cell motility [PMID:15193146], and participates in a GSK-3beta destruction complex with beta-catenin and APC to promote beta-catenin ubiquitination and turnover [PMID:20623542]. CTNND2 expression is transcriptionally activated by E2F1 and repressed by Hes1 binding to promoter E-boxes [PMID:21106062]. Loss-of-function disrupts neuronal migration in vivo [PMID:25473103] and impairs early neurogenesis with dysregulated WNT signaling [PMID:41502569]. A missense mutation (p.Glu1044Lys) causes familial cortical myoclonic tremor and epilepsy, with mutant protein failing to rescue the neurite-outgrowth phenotype of Ctnnd2 knockdown [PMID:29127138], and hemizygous loss at 5p15.2 correlates with the neurodevelopmental features of cri-du-chat syndrome [PMID:10673328].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System, R-HSA-1266738 Developmental Biology
- **partners:** SRGAP2, SPHK1, GSK3B, CTNNB1, APC, DNM2, PSEN1, CDH2
- **complexes:** GSK-3beta/beta-catenin/APC destruction complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | Medium | NPRAP/delta-catenin (CTNND2) was identified as a constituent of adherens junction plaques at the outer limiting zone (OLZ) of the retina, where it co-localizes with N-cadherin, alpha- and beta-catenin, p120, vinculin, symplekin, ZO-1, and plakophilin 2, but not plakoglobin, defining a novel type of adhering junction. | PMID:10413599 | Experimental Cell Research |
| 2000 | Medium | Delta-catenin (CTNND2) was originally discovered as a binding partner of presenilin-1 and maps to chromosome 5p15.2; hemizygous loss correlates with severe mental retardation in cri-du-chat syndrome, consistent with a neuronal-specific role in cell motility during early development. | PMID:10673328 | Genomics |
| 2004 | High | Delta-catenin/NPRAP directly interacts with sphingosine kinase 1 (SPHK1) via its seventh-to-tenth armadillo repeats, co-localizes with SPHK1 in rat hippocampal neurons, stimulates SPHK1 enzymatic activity in a dose-dependent manner in a purified system, and SPHK1 inhibition abolishes delta-catenin-induced cell motility in MDCK cells. | PMID:15193146 | The Biochemical Journal |
| 2008 | Medium | A somatic point mutation (-9 G>A) in the 5'-UTR of the delta-catenin (CTNND2) gene, found in prostate cancer but not adjacent benign tissue, increases delta-catenin expression by promoting translation (not transcription), as shown by chimeric luciferase reporter assays. | PMID:18978817 | Oncogene |
| 2010 | Medium | Delta-catenin/NPRAP (CTNND2) participates in the GSK-3beta destruction complex in neurons: it co-localizes and co-immunoprecipitates with GSK-3beta, beta-catenin, and APC; GSK-3beta inhibition increases delta-catenin protein levels; delta-catenin overexpression enhances GSK-3beta–beta-catenin interaction and promotes beta-catenin ubiquitination and turnover via proteasomal degradation. | PMID:20623542 | Journal of Neuroscience Research |
| 2010 | Medium | Hes1 (human homolog of Drosophila Hairy/enhancer of split) directly binds E-boxes on the delta-catenin (CTNND2) promoter and represses delta-catenin expression in cooperation with the activating transcription factor E2F1; suppression of Hes1 by gamma-secretase inhibitors or siRNA increases delta-catenin expression. | PMID:21106062 | Molecular Cancer |
| 2011 | Low | NPRAP/delta-catenin (CTNND2) undergoes nuclear translocation and regulates gene expression in a nuclear-localization-dependent manner, including upregulation of BCHE (linked to Alzheimer's disease), as demonstrated by overexpression, microarray, and localization experiments. | PMID:21811021 | Journal of Alzheimer's Disease |
| 2011 | Medium | NPRAP/delta-catenin (CTNND2) directly interacts with dynamin 2 (and also dynamin 1) as identified by co-immunoprecipitation from human SH-SY5Y cells followed by mass spectrometry, with co-localization confirmed in vivo; additional novel interactors include neurofilament alpha-internexin and IRF2 binding factors. | PMID:22022388 | PLoS ONE |
| 2014 | Medium | Morpholino knockdown of ctnnd2 in zebrafish embryos causes misplacement of a subpopulation of forebrain neurons between the diencephalon and telencephalon, demonstrating a direct role for CTNND2 in neuronal migration in vivo. | PMID:25473103 | Journal of Medical Genetics |
| 2017 | High | A missense mutation p.Glu1044Lys in CTNND2 causes familial cortical myoclonic tremor and epilepsy (FCMTE); knockdown of Ctnnd2 in cortical mouse neurons increases neurite outgrowth, rescued by wild-type but not mutant CTNND2, mirroring morphological abnormalities observed in postmortem FCMTE patient Purkinje cells. | PMID:29127138 | Neurology |
| 2021 | Medium | Ctnnd2 knockout mice show decreased hippocampal Rictor (mTORC2 component) expression, reduced actin polymerization, and decreased postsynaptic spine density in CA1 neurons; shRNA-mediated Rictor knockdown exacerbates spatial learning/memory deficits in both KO and wild-type mice, implicating the CTNND2–Rictor–mTORC2 axis in synaptic plasticity and spatial cognition. | PMID:34455763 | Frontiers in Bioscience |
| 2024 | High | CTNND2 is a major synaptic partner of SRGAP2; it slows synaptic maturation and promotes neuronal integrity during postnatal development, moderates neuronal excitation/excitability, and supports adult synapse maintenance. CTNND2 deficiency causes synaptic loss of SYNGAP1, and the human-specific protein SRGAP2C enhances CTNND2 synaptic accumulation in human neurons, linking CTNND2 regulation to synaptic neoteny. | PMID:39352808 | Cell Reports |
| 2025 | Medium | TMEM97 negatively regulates CTNND2 protein levels in retinal pigment epithelial (RPE) cells; CTNND2 in turn promotes ADAM10 expression, sustaining both E-cadherin and N-cadherin levels and driving partial epithelial-mesenchymal transition (pEMT) in RPE cells. | PMID:39995975 | Molecular Therapy: Nucleic Acids |
| 2025 | Medium | Loss-of-function variants in CTNND2 impair early neurogenesis in patient-derived neural stem cells, causing aberrant neural rosette formation; transcriptomic profiling reveals dysregulated WNT signaling, and pharmacological WNT pathway modulation partially rescues these defects, establishing delta-catenin as a regulator of WNT signaling during early neural development. | PMID:41502569 | Research Square (preprint) |
| 2025 | Medium | Delta-catenin (CTNND2) haploinsufficiency (heterozygous KO or G34S missense) in mice reduces synaptic delta-catenin and AMPA receptor levels in brain extracts and disrupts social behavior and fear learning; homozygous KO previously established that delta-catenin anchors AMPA receptors at excitatory synapses to regulate glutamatergic activity. | — | bioRxiv (preprint) |

## Citations

- PMID:10413599
- PMID:10673328
- PMID:15193146
- PMID:18978817
- PMID:20623542
- PMID:21106062
- PMID:21811021
- PMID:22022388
- PMID:25473103
- PMID:29127138
- PMID:34455763
- PMID:39352808
- PMID:39995975
- PMID:41502569
