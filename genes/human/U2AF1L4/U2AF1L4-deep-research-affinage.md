---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/U2AF1L4
affinage_run_date: 2026-06-10T10:51:56
uniprot_accession: Q9H665
self_evaluation_pairwise: win
n_discoveries: 7
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for U2AF1L4 (human)

## Current model (mechanistic narrative)

U2AF1L4 (U2AF26) is a small U2AF subunit paralog that acts as a splicing regulator and, through alternative splicing of its own transcript, a multifunctional switch coupling pre-mRNA processing to cytoplasmic and physiological outputs [PMID:11739736, PMID:24837677]. It associates with U2AF65 and can functionally substitute for U2AF35, enhancing U2AF65 binding to weak 3' splice sites to support constitutive and enhancer-dependent splicing, with both zinc fingers required for splicing activity and ZnF2 mediating the U2AF65 interaction and controlling protein stability [PMID:11739736, PMID:32116123]. Nuclear import of full-length U2AF26 depends on a C-terminal NLS in exons 7–8 and on interaction with P32, whereas a splice variant lacking exon 7/ZnF2 accumulates in the cytoplasm; this cytoplasmic isoform is induced upon T cell activation and activates translation when tethered to a 5'UTR, partially via ZnF1 [PMID:18460468, PMID:32116123]. In T cells U2AF26 promotes CD45RO formation by driving exon exclusion, an activity antagonized by direct interaction with the transcription factor Gfi1, so that the U2AF26:Gfi1 ratio sets CD45 isoform balance [PMID:16819553]. In circadian biology, light-induced alternative splicing shifts the reading frame to create a TIMELESS-homology C-terminus that destabilizes PERIOD1; U2af26-deficient mice show arrhythmic PERIOD1 and circadian mRNA defects, and this rhythmic splicing switch is driven by SRSF2 and SRSF7 acting on defined enhancer elements under temperature-regulated SR-protein phosphorylation [PMID:24837677, PMID:30200840].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003723 RNA binding, GO:0140110 transcription regulator activity, GO:0045182 translation regulator activity, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0005634 nucleus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-8953854 Metabolism of RNA, R-HSA-9909396 Circadian clock, R-HSA-168256 Immune System
- **partners:** U2AF65, GFI1, P32
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | U2AF26 (U2AF1L4) associates with U2AF65 and can functionally substitute for U2AF35 in both constitutive and enhancer-dependent splicing. The RS domain of the small U2AF subunit is not required for splicing enhancer function. U2AF26 functions by enhancing the binding of U2AF65 to weak 3' splice sites. | PMID:11739736 | Molecular and cellular biology |
| 2006 | High | U2AF26 promotes formation of the CD45RO isoform by facilitating exon exclusion in CD45 alternative splicing. The transcription factor Gfi1 directly interacts with U2AF26 and antagonizes this exon exclusion, thereby promoting CD45RB formation. The relative abundance of U2AF26 and Gfi1 determines the ratio of CD45 isoforms. | PMID:16819553 | Nature immunology |
| 2006 | Low | A splice variant of U2AF1L3 (alias for U2AF1L4) was cloned; RT-PCR shows this isoform has a different expression pattern from the full-length gene and is highly expressed in heart, brain, and lung. | PMID:17312947 | DNA sequence : the journal of DNA sequencing and mapping |
| 2008 | High | U2AF26 (full-length) is nuclear and displays active nucleo-cytoplasmic shuttling, whereas the splice variant lacking exon 7 (U2AF26ΔE7) is localized in the cytoplasm. A nuclear localization sequence (NLS) in the C-terminal exons 7 and 8 is required for nuclear import. The protein P32 interacts with U2AF26 through this C-terminal domain, and this interaction is required for nuclear translocation of U2AF26. | PMID:18460468 | The Journal of biological chemistry |
| 2014 | High | Light-inducible alternative splicing of U2af26 shifts the reading frame to generate a C-terminal domain with homology to Drosophila TIMELESS. This new U2AF26 variant destabilizes PERIOD1 protein. U2AF26-deficient mice show nearly arrhythmic PERIOD1 protein levels and broad defects in circadian mRNA expression in peripheral clocks, and display increased phase advance adaptation following jet lag. | PMID:24837677 | Molecular cell |
| 2018 | High | Oscillating alternative splicing of U2af26 is controlled by a complex network of cis-regulatory sequences, including two enhancer elements whose combined activity is necessary for rhythmic splicing. SRSF2 (binding within exon 6, mapped to single-nucleotide resolution) and SRSF7 cooperate to drive oscillating U2af26 alternative splicing. Temperature-regulated SR protein phosphorylation controls this rhythmic AS. | PMID:30200840 | RNA biology |
| 2020 | High | Both zinc finger (ZnF) domains of U2AF26 are required for splicing regulation. ZnF2, but not ZnF1, controls U2AF26 protein stability and contributes to interaction with U2AF65. A naturally occurring splice variant of U2AF26 lacking ZnF2 is strongly induced upon primary mouse T cell activation, localizes to the cytoplasm, and participates in activating translation. An MS2 tethering assay shows that cytoplasmic U2AF26 increases translation when localized to the 5'UTR of a model mRNA, partially dependent on ZnF1. | PMID:32116123 | RNA biology |

## Citations

- PMID:11739736
- PMID:16819553
- PMID:17312947
- PMID:18460468
- PMID:24837677
- PMID:30200840
- PMID:32116123
