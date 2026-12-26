---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP5PD
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O75947
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP5PD (human)

## Current model (mechanistic narrative)

ATP5PD (ATP5H, subunit d) is a stator stalk subunit of the mitochondrial F1Fo-ATP synthase that is required for assembly of the holocomplex: its depletion blocks joining of the stator stalk to the rotor module, causing accumulation of separate F1-c-ring and b-e-g stator sub-intermediates [PMID:26297831]. It directly contacts the F0 subunit ATP5F1, an interaction that is reduced in interfibrillar mitochondria of diabetic hearts in parallel with falling ATP synthase activity [PMID:23872101]. Beyond its structural role, epigenetic silencing of ATP5H in tumor cells drives ROS accumulation and normoxic HIF-1α stabilization, conferring a stem-like, invasive, therapy-resistant phenotype that is reversed by antioxidant treatment [PMID:30124467], and its expression is regulated downstream of CaMKK2/NCLX signaling in liver cancer cells where it controls mitochondrial ATP production and cell migration [PMID:38020296]. A model-organism study links loss of the ATP5H ortholog to enhanced amyloid-β proteotoxicity [PMID:28242297]. No structural model of how subunit d bridges the stator and rotor modules has been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005739 mitochondrion
- **pathway (Reactome):** R-HSA-1430728 Metabolism
- **partners:** ATP5F1
- **complexes:** F1Fo-ATP synthase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2018 | High | Epigenetic loss of ATP5H (ATP synthase subunit d) in tumor cells leads to ROS accumulation and HIF-1α stabilization under normoxia, conferring a stem-like and invasive phenotype and cross-resistance to immunotherapy, chemotherapy, and radiotherapy. In vivo antioxidant delivery reversed these phenotypic changes and resensitized tumor cells to therapy. | PMID:30124467 | The Journal of Clinical Investigation |
| 2013 | Medium | ATP5H (subunit d of the ATP synthase F0 complex) directly interacts with ATP5F1 (another F0 subunit), and both interactions are significantly decreased in interfibrillar mitochondria (IFM) of type 1 diabetic hearts, coinciding with decreased ATP synthase activity. | PMID:23872101 | Life Sciences |
| 2015 | High | Knockdown of the d-subunit (ATP5H/ATP5PD) in human cells prevents formation of the ATP synthase holocomplex; instead, two separate subcomplexes accumulate: one containing the central rotor shaft plus catalytic subunits (F1-c-ring) and one containing stator stalk components (b-e-g complex), establishing that ATP5H is required for final assembly of the stator stalk with the rotor module. | PMID:26297831 | FEBS Letters |
| 2017 | Medium | Knockdown of C. elegans ortholog of ATP5H is associated with increased amyloid-β toxicity in a transgenic C. elegans Aβ proteotoxicity model, placing ATP5H in a pathway relevant to Aβ-mediated neurodegeneration. | PMID:28242297 | Alzheimer's & Dementia |
| 2023 | Medium | Dihydroartemisinin (DHA) reduces ATP5H protein and mRNA expression in liver cancer cells via the CaMKK2/NCLX signaling pathway; knockdown of NCLX reproduced CaMKK2-mediated downregulation of ATP5H, placing ATP5H downstream of CaMKK2/NCLX in regulation of mitochondrial ATP production and cell migration/invasion. | PMID:38020296 | Oncology Letters |
| 2021 | Low | ATP5H (ATP5PD) protein abundance is elevated in spermatozoa from patients with repetitive fertilization failure after ICSI compared to controls with normal fertilization rates, suggesting altered mitochondrial function associated with fertilization failure. | PMID:33615715 | Andrology |
| 2012 | Low | ATP5H is detected in both mitochondrial and nuclear fractions of MCF7 breast cancer cells, indicating dual subcellular localization of this oxidative phosphorylation subunit. | PMID:23051583 | Journal of Proteome Research |
| 2021 | Low | In a FACS-based workflow, ATP5H (nuclear-encoded mitochondrial protein) protein levels are used as a reference for mitochondrial content, and the ratio of MTCO1 (mtDNA-encoded) to ATP5H fluorescence intensity reports on mtDNA genomic stability, since MTCO1 is selectively depleted when mtDNA is damaged. | PMID:35937039 | BioChem |

## Citations

- PMID:23051583
- PMID:23872101
- PMID:26297831
- PMID:28242297
- PMID:30124467
- PMID:33615715
- PMID:35937039
- PMID:38020296
