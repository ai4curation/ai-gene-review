---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN7L3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q14CW9
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for ATXN7L3 (human)

## Current model (mechanistic narrative)

ATXN7L3 is a non-enzymatic adaptor subunit of the SAGA/TFTC-STAGA deubiquitination module that is essential for histone H2B (and H2A) deubiquitination and for full transcriptional activation by nuclear receptors [PMID:18206972]. Within the module it functions as the obligate cofactor that activates the catalytic USP subunit: knockdown of ATXN7L3 inactivates SAGA DUB activity and drives a strong global increase in H2Bub1, establishing this module as the major H2Bub deubiquitinase in human cells, with activity controlled allosterically through ATXN7L3 contacts to other module subunits including ATXN7 and ENY2 [PMID:21746879]. ATXN7L3 acts as a shared adaptor for at least three distinct deubiquitinases—USP22, USP27X, and USP51—which compete for ATXN7L3/ENY2 binding, so ATXN7L3 coordinately sets global H2Bub1 levels rather than serving a single enzyme [PMID:27132940]. Through this control of H2Bub1, ATXN7L3 regulates a defined subset of genes by being recruited to specific promoters and modulating local H2B ubiquitination, contributing to ERα coactivation [PMID:33186807], cell migration upstream of RNF20-deposited H2Bub1 [PMID:28604753], and the dynamics of RNA Pol II transcriptional elongation [PMID:36659919]. ATXN7L3 is essential for mouse embryonic development, with null embryos dying at mid-gestation accompanied by strongly elevated H2Bub1 [PMID:33731875]. A recurrent heterozygous nonsense variant that reduces ATXN7L3 protein and impairs H2Bub1 deubiquitylation causes a syndromic neurodevelopmental disorder with developmental delay, hypotonia, and distinctive facial features [PMID:38753057].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060090 molecular adaptor activity, GO:0098772 molecular function regulator activity, GO:0140110 transcription regulator activity
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-4839726 Chromatin organization, R-HSA-392499 Metabolism of proteins
- **partners:** USP22, ENY2, ATXN7, USP27X, USP51, ATXN7L3B, TRRAP
- **complexes:** SAGA/TFTC-STAGA deubiquitination module

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | High | ATXN7L3 is a subunit of the deubiquitination (DUB) module within the TFTC/STAGA (GCN5 HAT-containing) complexes, and together with USP22 and ENY2, forms the module responsible for histone H2A and H2B deubiquitination activity. ATXN7L3 is required as a cofactor for full transcriptional activity by nuclear receptors. | PMID:18206972 | Molecular cell |
| 2011 | High | ATXN7L3 allosterically regulates USP22 through multiple interactions with different domains of other SAGA DUB module subunits (ATXN7, ATXN7L3, ENY2). Downregulation of ATXN7L3 by shRNA specifically inactivates SAGA deubiquitination activity, leading to a strong increase of global H2B ubiquitination, establishing SAGA as the major H2Bub deubiquitinase in human cells. SAGA DUB activity is required for full activation of SAGA-dependent inducible genes. | PMID:21746879 | Molecular and cellular biology |
| 2016 | High | Depletion of ATXN7L3 (a non-enzymatic component) increases global H2Bub1 levels, in contrast to USP22 depletion which decreases H2Bub1. ATXN7L3 and ENY2 coordinate activities of multiple H2B deubiquitinases: USP27X and USP51 (newly discovered DUBs) function independently of SAGA and compete with USP22 for ATXN7L3 and ENY2 binding. Thus, ATXN7L3 serves as a shared adaptor protein enabling activity of at least three distinct DUBs (USP22, USP27X, USP51). | PMID:27132940 | Molecular cell |
| 2016 | High | ATXN7L3B (a paralog sharing 74% identity with the N-terminal region of ATXN7L3) competes with ATXN7L3 for ENY2 binding in vitro, and the resulting USP22-ATXN7L3B-ENY2 complex cannot efficiently deubiquitinate H2Bub1 in vitro. ATXN7L3B localizes to the cytoplasm, and its overexpression increases H2Bub1 levels (opposite to ATXN7L3 overexpression), establishing cytoplasmic ATXN7L3B as an indirect negative regulator of the SAGA DUB module through ENY2 competition. | PMID:27601583 | Molecular and cellular biology |
| 2017 | Medium | ATXN7L3 KD increases H2Bub1 levels and reduces cell migration in mammary epithelial and breast cancer cells. The anti-migratory effect of ATXN7L3 KD is abolished by simultaneous RNF20 KD, placing ATXN7L3 upstream of H2Bub1 in the regulation of cell migration. | PMID:28604753 | Oncogene |
| 2021 | High | ATXN7L3 is essential for normal mouse embryonic development; Atxn7l3-/- embryos show developmental delay at E7.5 and die at mid-gestation. Loss of ATXN7L3 causes a strong increase in global H2Bub1 levels in null embryos and derived cell lines. Transcriptomic analysis of Atxn7l3-/- mESCs and MEFs shows that ATXN7L3-related DUB activity regulates only a subset of genes, and the strong H2Bub1 increase does not correlate with global changes in RNA Pol II occupancy or elongation. | PMID:33731875 | Cell death and differentiation |
| 2020 | Medium | ATXN7L3 functions as a coactivator for ERα-mediated transactivation in HCC cells, contributing to enhanced SMAD7 transcription. ATXN7L3 is recruited to the promoter regions of the SMAD7 gene and regulates histone H2B ubiquitination levels at that locus to enhance transcription. | PMID:33186807 | EBioMedicine |
| 2015 | Low | ATXN7L3 associates with the adenovirus E1A transforming region protein complex via TRRAP, as part of a deubiquitinase complex containing USP22, ATXN7, and ATXN7L3. | PMID:26559831 | Journal of virology |
| 2022 | Medium | ATXN7L3-mediated DUB activity influences RNA Pol II elongation speed; deficient ATXN7L3-mediated DUB activity leads to increased elongation rates in non-irradiated and UV-irradiated cells. H2Bub levels in the 5' region of genes depend on intron-exon architecture and follow RNAPII local concentration and speed. | PMID:36659919 | Computational and structural biotechnology journal |
| 2024 | Medium | A recurrent heterozygous nonsense variant in ATXN7L3 [c.340C>T; p.(Arg114Ter)] reduces ATXN7L3 protein levels in patient fibroblasts and impairs deubiquitylation activity, as shown by increased histone H2Bub1 levels. This establishes ATXN7L3 loss-of-function variants as the cause of a syndromic neurodevelopmental disorder (developmental delay, hypotonia, distinctive facial features). | PMID:38753057 | Brain : a journal of neurology |
| 2024 | Medium | ATXN7L3-associated deubiquitinases mediate rapid deubiquitination of H2Bub1 in response to formaldehyde (FA) treatment, as a direct chromatin damage response independent of DNA damage signaling. This H2Bub1 loss was shown to be important for robust ATM/ATR signaling, efficient S-phase checkpoint, and suppression of micronuclei formation. | PMID:39254477 | Molecular carcinogenesis |
| 2025 | Low | ATXN7L3 mediates TLR4/NF-κB signaling pathway regulation through histone H2B monoubiquitylation in trophoblasts; metformin corrects trophoblastic glycometabolic reprogramming and inflammation via ATXN7L3. ATXN7L3 was identified through proteomic screening and validated by ChIP and Co-IP assays at TLR4 promoter regions. | PMID:40209519 | Placenta |

## Citations

- PMID:18206972
- PMID:21746879
- PMID:26559831
- PMID:27132940
- PMID:27601583
- PMID:28604753
- PMID:33186807
- PMID:33731875
- PMID:36659919
- PMID:38753057
- PMID:39254477
- PMID:40209519
