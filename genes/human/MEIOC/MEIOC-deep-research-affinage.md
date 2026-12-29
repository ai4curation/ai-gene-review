---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MEIOC
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: A2RUB1
self_evaluation_pairwise: win
n_discoveries: 11
citation_count: 11
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for MEIOC (human)

## Current model (mechanistic narrative)

MEIOC is a conserved, germ-cell-specific post-transcriptional regulator that enforces the mitosis-to-meiosis transition during gametogenesis [PMID:26742488, PMID:28380054]. It functions as a subunit of a complex with the RNA helicase YTHDC2 and the RNA-binding protein RBM46, which together recognize U-rich/AAUCAU motifs in the 3' UTRs of mitotic transcripts (including CCNA2, Lin28a, Mga, and E2f6) and target them for degradation [PMID:36001654, PMID:42217413]. By destabilizing these mitotic and repressor mRNAs, the complex both suppresses the somatic/mitotic cell-cycle program and derepresses meiosis-associated genes such as Meiosin, conferring competence to respond to retinoic acid and fully activate the STRA8-MEIOSIN program [PMID:38884383]. Loss of MEIOC causes germ cells to retain mitotic-like behavior—premature chromosome condensation, spindle assembly, and CCNA2 mis-expression—and fail to maintain extended meiotic prophase [PMID:28380054]. In oogenesis MEIOC additionally suppresses mitotic cycling before meiotic entry and participates in a positive feedback loop with STRA8-MEIOSIN downstream of BMP signaling [PMID:41287933]. In humans, pathogenic YTHDC2 variants destabilize the MEIOC/RBM46 complex and cause failure to silence the mitotic program in cells expressing meiosis markers, linking the complex to non-obstructive azoospermia [PMID:42249589].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003723 RNA binding, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-8953854 Metabolism of RNA, R-HSA-1640170 Cell Cycle
- **partners:** YTHDC2, RBM46, PIWIL1
- **complexes:** YTHDC2/MEIOC/RBM46 mRNA decay complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2016 | High | MEIOC is a meiosis-specific protein required for fertility; MEIOC prevents meiotic transcript degradation and interacts with an RNA helicase (YTHDC2) that binds numerous meiotic mRNAs, establishing a post-transcriptional stabilization role for meiotic transcripts. | PMID:26742488 | Nature communications |
| 2017 | High | MEIOC is required to maintain extended meiotic prophase I in mice; Meioc-deficient germ cells prematurely condense chromosomes and assemble a spindle (mitotic-like behavior). MEIOC interacts with YTHDC2, and together they pull down an overlapping set of mitosis-associated transcripts, promoting a meiotic (rather than mitotic) cell cycle program via post-transcriptional control. | PMID:28380054 | PLoS genetics |
| 2018 | High | MEIOC is a binding partner of YTHDC2 (ketu mutant mice phenocopy Meioc mutants); Meioc and Ythdc2 mutants share identical defects in transitioning from spermatogonial to meiotic gene expression programs, placing MEIOC and YTHDC2 in the same pathway for meiotic entry. | PMID:29360036 | eLife |
| 2022 | High | RBM46 is a component of the YTHDC2/MEIOC complex; RBM46 binds 3' UTRs of mitotic transcripts within 100 nucleotides of YTHDC2 U-rich motifs and targets these transcripts for degradation. Testis-specific Rbm46 knockout phenocopies global Ythdc2 or Meioc knockout, establishing RBM46/YTHDC2/MEIOC as the major post-transcriptional regulator for downregulating mitotic transcripts during meiosis entry. | PMID:36001654 | Science advances |
| 2024 | High | MEIOC, acting with YTHDC2 and RBM46, destabilizes mRNA targets including transcriptional repressors E2f6 and Mga in mitotic spermatogonia, thereby derepressing Meiosin and other meiosis-associated genes. This mRNA decay activity confers molecular competence for spermatogenic cells to respond to retinoic acid and fully activate STRA8-MEIOSIN for meiotic initiation. MEIOC mediates transcriptomic changes before meiotic initiation, earlier than previously appreciated. | PMID:38884383 | Development (Cambridge, England) |
| 2024 | Medium | YTHDC2 interacts with MEIOC and multiple other RNA-binding proteins in early and late spermatocytes; MEIOC co-localizes with YTHDC2 in RNA granules in late spermatocytes, suggesting MEIOC participates in granule-based post-transcriptional regulation at multiple steps of meiosis. | PMID:39378093 | Proceedings of the National Academy of Sciences of the United States of America |
| 2025 | Medium | In zebrafish, Meioc colocalizes with Piwil1 in perinuclear germ granules. Meioc depletion causes Piwil1 to accumulate in nucleoli where it interacts with 45S pre-rRNA and represses rRNA transcription via H3K9me3 and CpG methylation at 45S-rDNA. Thus, Meioc prevents nucleolar localization of Piwil1 to enable upregulation of rRNA transcripts required for spermatogonial stem cell (SSC) differentiation. | PMID:40705004 | eLife |
| 2025 | Medium | Overexpression of MEIOC (together with BCL2 and HOXB5 or BOLL) in human iPSCs, combined with DNMT1 inhibition and retinoid signaling activation, is sufficient to activate meiosis in vitro, establishing MEIOC as a pro-meiotic factor capable of driving meiotic entry in human cells. | PMID:40815662 | Science advances |
| 2026 | High | In mouse oogenesis, MEIOC prevents continued mitotic cycling prior to meiotic entry by contributing to downregulation of G1/S cyclin CCNA2 at both transcript and protein levels. MEIOC also promotes meiotic entry by increasing Meiosin transcript abundance, activating STRA8-MEIOSIN. Since STRA8-MEIOSIN upregulates Meioc, MEIOC and STRA8-MEIOSIN form a positive feedback loop. BMP signaling promotes meiotic entry by upregulating MEIOC. | PMID:41287933 | Development (Cambridge, England) |
| 2026 | Medium | In human NOA patients with pathogenic YTHDC2 variants, MEIOC and RBM46 protein levels are significantly decreased in testes, while mitotic cell cycle regulators (CCNA2, CCND1, WEE1) are aberrantly upregulated in cells expressing meiosis markers, indicating that disruption of YTHDC2 destabilizes the MEIOC/RBM46 complex and causes failure to silence the mitotic program upon meiotic entry. | PMID:42249589 | Human reproduction (Oxford, England) |
| 2026 | Medium | In female germ cells, RBM46 deficiency derepresses CCNA2 and causes meiotic arrest. Ectopic co-expression of RBM46, MEIOC, and YTHDC2 in HEK293T cells promotes degradation of reporter mRNAs bearing Lin28a or Mga 3' UTRs; deletion of the RBM46-binding motif 'AAUCAU' within Lin28a 3'UTR reduces this degradation, demonstrating that the RBM46/MEIOC/YTHDC2 complex mediates mRNA decay through specific 3' UTR sequences. | PMID:42217413 | Biochemical and biophysical research communications |

## Citations

- PMID:26742488
- PMID:28380054
- PMID:29360036
- PMID:36001654
- PMID:38884383
- PMID:39378093
- PMID:40705004
- PMID:40815662
- PMID:41287933
- PMID:42217413
- PMID:42249589
