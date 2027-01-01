---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TNRC18
affinage_run_date: 2026-06-10T10:51:55
uniprot_accession: O15417
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 7
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TNRC18 (human)

## Current model (mechanistic narrative)

TNRC18 is a chromatin regulator that enforces silencing of endogenous retroviruses by coupling histone-mark recognition to co-repressor recruitment [PMID:37938770]. Its C-terminal bromo-adjacent homology (BAH) domain functions as an H3K9me3 reader, while its N-terminal segment serves as a platform that directly recruits HDAC-Sin3-NCoR co-repressor complexes, thereby silencing H3K9me3-demarcated ERV class I (ERV1) elements such as LTR12; disrupting BAH-H3K9me3 engagement derepresses ERV expression, alters cis-regulatory landscapes, and causes neonatal death in mice [PMID:37938770]. In myeloid cells, TNRC18 supports LPS-dependent gene activation and IL-1β production by modulating H3K27 acetylation around inflammatory regulatory regions, with a risk variant that lowers TNRC18 expression reproducing the signaling defect [PMID:41285767]. The chromosomal locus encoding TNRC18 is recurrently involved as a fusion partner with RARA in variant acute promyelocytic leukemia lacking the classic PML-RARA translocation [PMID:33428799, PMID:38131515, PMID:39380948, PMID:38322455].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0042393 histone binding, GO:0140110 transcription regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005694 chromosome
- **pathway (Reactome):** R-HSA-4839726 Chromatin organization, R-HSA-168256 Immune System
- **partners:** HDAC, SIN3, NCOR, RARA
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2023 | High | The C-terminal bromo-adjacent homology (BAH) domain of TNRC18 specifically recognizes H3K9me3, functioning as an H3K9me3 reader. The N-terminal segment of TNRC18 serves as a platform to directly recruit co-repressors including HDAC-Sin3-NCoR complexes, thereby enforcing silencing of H3K9me3-demarcated ERV class I (ERV1) elements such as LTR12. Point mutagenesis disrupting TNRC18(BAH)-H3K9me3 engagement caused neonatal death in mice and derepressed ERV expression in multiple mammalian cell models, affecting cis-regulatory element landscapes and gene expression programs. | PMID:37938770 | Nature |
| 2025 | High | TNRC18 knockout in human myeloid-derived U937 cells primarily reduces LPS-dependent gene activation and cytokine (IL-1β) production. This effect occurs through modulation of H3K27 acetylation around inflammatory regulatory regions, and TNRC18 acts via its protein interaction network. A Finnish-enriched risk variant (rs748670681) decreases TNRC18 expression and reproduces the loss of LPS-dependent signaling phenotype. | PMID:41285767 | Nature communications |
| 2021 | Low | TNRC18 is disrupted by a balanced chromosomal translocation breakpoint at 7p22, and the resulting disruption leads to reduced TNRC18 expression in the patient's peripheral blood, associating TNRC18 loss with a neurodevelopmental phenotype. | PMID:32535594 | Cytogenetic and genome research |
| 2024 | Low | Structural prediction of the TNRC18 protein indicates that its two conserved domains (BAH and Tudor) interact with each other, and the valine residue affected by a disease-associated mutation is positioned close to both domains, suggesting these domains form a functional unit. | PMID:38188848 | Clinical case reports |
| 2021 | Medium | A TNRC18-RARA fusion gene was identified in variant acute promyelocytic leukemia lacking the classic t(15;17)/PML-RARA translocation, establishing TNRC18 as a fusion partner for RARA in a leukemic context. | PMID:33428799, PMID:38131515, PMID:39380948, PMID:38322455 | Molecular carcinogenesis |
| 2023 | Low | In cells harboring the TNRC18::RARA fusion, venetoclax acts synergistically with ATRA to induce cell differentiation, overcoming ATRA resistance, suggesting the TNRC18::RARA fusion protein retains RARA-dependent differentiation capacity that can be pharmacologically engaged. | PMID:38131515 | Molecular carcinogenesis |
| 2025 | Medium | A noncoding variant at the TNRC18 locus governs TNRC18 expression specifically in primary T cells, as demonstrated by base editing combined with single-cell transcriptomics (STAG-seq), linking regulatory variation to TNRC18 transcript levels in an immune cell-type-specific manner. | PMID:bio_10.1101_2025.03.12.642879 | bioRxiv |

## Citations

- PMID:32535594
- PMID:33428799
- PMID:37938770
- PMID:38131515
- PMID:38188848
- PMID:38322455
- PMID:39380948
- PMID:41285767
- PMID:bio_10.1101_2025.03.12.642879
