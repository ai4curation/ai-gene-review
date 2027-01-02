---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GZMK
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: P49863
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GZMK (human)

## Current model (mechanistic narrative)

GZMK is a serine protease expressed by effector memory T cells that acts as an extracellular, largely sub-cytolytic inflammatory effector across multiple tissues [PMID:33271118]. Its defining biochemical activity is proteolytic: recombinant GZMK cleaves complement components C2, C3, C4, and C5 to drive cascade activation, and this protease activity is required for GZMK+CD8+ T cells to exacerbate airway disease in vivo [PMID:39814882]. Beyond complement, GZMK reduces epithelial E-cadherin to promote colorectal tumor progression [PMID:36347862], activates interferon signaling and impairs mitochondrial integrity in epithelial targets [PMID:41162286], and can cleave the therapeutic antibody cetuximab, an activity blocked by the inhibitor SPINK1 [PMID:31911942]. GZMK also reprograms stromal and myeloid cells, inducing fibroblast proliferation and NF-κB-dependent IL-1β/IL-6/TNFα production [PMID:41139274], driving fibrosis-associated COL1A1 and FN1 expression [PMID:39740295], potentiating TLR-4 macrophage activation [PMID:39053388], and physically binding CCL5 to activate ERK signaling in synovial fibroblasts [PMID:39489858]. In contrast to its broadly pro-inflammatory roles, GZMK suppresses osteoclastogenesis by inhibiting p38-MAPK signaling [PMID:40622431]. The gene maps to chromosome 16p13.3 and contains six exons with a GC-rich minimal promoter bearing an AP-1/Sp-1 site [PMID:10600542].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016787 hydrolase activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-168256 Immune System
- **partners:** CCL5, SPINK1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2025 | High | GZMK cleaves complement components C2, C3, C4, and C5, collectively contributing to activation of the complement cascade; this proteolytic activity is required for GZMK-expressing CD8+ T cells to exacerbate airway disease, as shown by pharmacological inhibition and genetic ablation of GZMK. | PMID:39814882 | Nature |
| 2019 | Medium | GZMK stored in CD4+CCR5high effector memory T cells induces local ICAM1 aggregation on primary brain microvascular endothelial cells, enabling transcellular (rather than paracellular) diapedesis through unstimulated endothelium for CNS immune surveillance. | PMID:31563951 | Brain : a journal of neurology |
| 2022 | Medium | GZMK decreases E-cadherin on intestinal epithelium downstream of contact-mediated interaction between CD15high neutrophils and CD8+ T cells, promoting tumor progression in colorectal cancer. | PMID:36347862 | Nature communications |
| 2020 | Medium | GZMK enhances inflammatory functions of non-immune stromal cells; activated age-associated GZMK+CD8+ T cells (Taa cells) are the primary cellular source of GZMK in aged tissues. | PMID:33271118 | Immunity |
| 2020 | Medium | GZMK (referred to as PRSS in the paper, an alias of GZMK) can cleave cetuximab (a therapeutic monoclonal antibody), leading to resistance; SPINK1, a serine protease inhibitor, blocks this activity and restores antibody efficacy in xenograft models. | PMID:31911942 | Science advances |
| 2024 | Medium | GZMK promotes cell proliferation, migration, invasion, and inflammation in collagen-induced arthritis synovial fibroblasts, and interacts physically with CCL5 (confirmed by co-immunoprecipitation) to activate ERK signaling. | PMID:39489858 | Inflammation |
| 2024 | Medium | GZMK induces expression of fibrosis-essential proteins COL1A1 and FN1 in human fibroblasts, implicating GZMK as a pro-fibrotic effector molecule in bronchiolitis obliterans syndrome. | PMID:39740295 | EBioMedicine |
| 2024 | Medium | GZMK activates interferon signaling in epithelial cells and impairs mitochondrial integrity, representing a sub-cytolytic effector mechanism linking GZMK+CD8+ T cells to type I interferon responses in Sjögren's disease salivary glands. | PMID:41162286 | Annals of the rheumatic diseases |
| 2024 | Medium | Recombinant GZMK inhibits osteoclastogenesis in primary bone marrow macrophages in a concentration-dependent manner by suppressing the MAPK (p38) signaling pathway; the MAPK agonist partially reverses this inhibitory effect. | PMID:40622431 | Calcified tissue international |
| 2025 | Medium | GZMK promotes fibroblast cell proliferation and production of inflammatory factors (IL-1β, IL-6, TNFα) through activation of the NF-κB pathway; a mouse model of rosacea was established by GZMK administration, reproducing rosacea-like symptoms. | PMID:41139274 | FASEB journal |
| 2024 | Medium | GZMK potentiates LPS-stimulated THP-1 macrophage activation via the TLR-4 pathway, significantly enhancing secretion of IP-10, MIG, and MCP-1 and increasing TNF-α+ cell proportion. | PMID:39053388 | Molecular immunology |
| 1999 | Medium | The GZMK/esp-1 gene spans approximately 4.6 kb, consists of 6 exons and 5 introns, maps to chromosome 16p13.3, and has a transcription initiation site at nucleotide position -106; a GC-rich region between -106 and -189 containing an AP-1/Sp-1 binding site is responsible for minimum promoter activity. | PMID:10600542 | Biochemical and biophysical research communications |

## Citations

- PMID:10600542
- PMID:31563951
- PMID:31911942
- PMID:33271118
- PMID:36347862
- PMID:39053388
- PMID:39489858
- PMID:39740295
- PMID:39814882
- PMID:40622431
- PMID:41139274
- PMID:41162286
