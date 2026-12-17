---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASTN2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75129
self_evaluation_pairwise: win
faith_pct: 83.33333333333333
n_discoveries: 5
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASTN2 (human)

## Current model (mechanistic narrative)

ASTN2 is a neuronal transmembrane protein that governs the endocytic trafficking and surface levels of membrane proteins during brain development and at synapses [PMID:20573900, PMID:30242134]. It was first defined as a binding partner of ASTN1, forming a complex that regulates ASTN1 surface expression during glial-guided neuronal migration of cerebellar granule neurons; this trafficking is Dynamin-dependent, and blocking Dynamin reversibly arrests neuronal locomotion along Bergmann glial fibers [PMID:20573900]. In postmigratory cerebellar Purkinje cells, ASTN2 localizes to endocytic and autophagocytic vesicles and binds multiple synaptic proteins, driving their endocytosis to tune both excitatory and inhibitory synaptic strength; this activity requires its FNIII domain [PMID:30242134]. Genetic deletion in mice produces ASD-like behavior, altered Purkinje cell synaptic currents, increased Bergmann glia volume, region-specific changes in dendritic spine density, and marked upregulation of its partner ASTN1, confirming that ASTN1 levels are a key downstream readout of ASTN2 function [PMID:39150780]. Loss of ASTN2 also perturbs monoaminergic systems and neuronal morphology, reducing striatal dopamine content, altering serotonin/dopamine turnover, and decreasing spine density and PSD95 in hippocampus and prefrontal cortex [PMID:36807153]. In ASTN2-deleted human iPSC-derived neurons, ZNF558 expression is reduced, derepressing the mitophagy gene SPATA18 and increasing mitophagy activity [PMID:38830862].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0038024 cargo receptor activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0031410 cytoplasmic vesicle, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-112316 Neuronal System
- **partners:** ASTN1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | ASTN2 forms a protein complex with ASTN1 and regulates the surface expression (trafficking) of ASTN1 during glial-guided neuronal migration in cerebellar granule neurons. Live imaging of Venus-tagged ASTN1 in migrating neurons showed ASTN1 accumulates in the forward aspect of the leading process. Inhibition of Dynamin (by Dynasore) reversibly arrested neuronal migration, indicating that endocytic receptor trafficking is required for neuronal locomotion along Bergmann glial fibers. | PMID:20573900 | The Journal of neuroscience |
| 2018 | High | ASTN2 binds to and regulates the surface expression of multiple synaptic proteins (beyond ASTN1) in postmigratory neurons via endocytosis, leading to modulation of synaptic activity. In cerebellar Purkinje cells, ASTN2 localizes primarily to endocytic and autophagocytic vesicles in the soma and subsets of dendritic spines. Overexpression of ASTN2 increases inhibitory and excitatory postsynaptic activity and reduces levels of ASTN2 binding partners; this effect requires the FNIII domain (overexpression of ASTN2 lacking the FNIII domain failed to produce these effects). | PMID:30242134 | Proceedings of the National Academy of Sciences of the United States of America |
| 2024 | High | Genetic deletion of ASTN2 in mice (global KO and Purkinje cell-specific cKO) causes ASD-like behavioral phenotypes and altered cerebellar circuit properties. Global KO results in reduced spontaneous EPSC frequency and increased amplitudes of both spontaneous EPSCs and IPSCs in Purkinje cells. Proteomic analysis of KO cerebellum shows marked upregulation of ASTN1, and immunohistochemistry/EM reveals increased Bergmann glia volume in the molecular layer. Golgi staining shows region-specific changes in Purkinje cell dendritic spine density and filopodia numbers. | PMID:39150780 | Proceedings of the National Academy of Sciences of the United States of America |
| 2024 | Medium | In ASTN2-deleted human neuronal cells (derived from genome-edited and patient iPSCs), expression of ZNF558 (a gene expressed in human forebrain neural progenitor cells) is greatly reduced, leading to upregulation of the mitophagy-related gene SPATA18 (normally repressed by ZNF558) and increased mitophagy activity. | PMID:38830862 | Translational psychiatry |
| 2023 | Medium | ASTN2-deficient (CRISPR/Cas9 KO) mice show decreased dopamine content in the striatum and increased serotonin/dopamine turnover in the striatum, nucleus accumbens, and amygdala. Morphological analyses reveal thinning of neural cell layers in the hippocampus, reduction of neural cell bodies in the prefrontal cortex, and decreased spine density and PSD95 protein in both regions, establishing ASTN2's role in maintaining neuronal morphology and monoaminergic systems. | PMID:36807153 | Journal of neurochemistry |

## Citations

- PMID:20573900
- PMID:30242134
- PMID:36807153
- PMID:38830862
- PMID:39150780
