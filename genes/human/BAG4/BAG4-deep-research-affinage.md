---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BAG4
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O95429
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BAG4 (human)

## Current model (mechanistic narrative)

BAG4 (SODD) is a Hsc70/Hsp70 co-chaperone that integrates death-receptor signaling, PI3K/Akt and RAF/MEK/ERK growth signaling, and chaperone-dependent stress responses [PMID:12058034, PMID:21712384, PMID:37107587]. Its defining structural feature is a minimal three-helix BAG domain about one-third shorter than that of BAG1, which binds Hsc70 and modulates its chaperone activity, placing BAG4 in a structural subfamily with BAG3 and BAG5 [PMID:12058034]. At the death receptor, BAG4 acts as a negative regulator of TNFR1-driven inflammatory signaling: loss of BAG4 accelerates TNF-induced NF-κB activation and amplifies cytokine responses without sensitizing the apoptotic arm [PMID:12748303]. As a signaling adaptor, BAG4 forms complexes with the inositol 5-phosphatases SKIP, SHIP1 and SHIP2 and inhibits SKIP catalytic activity, sustaining PI(3,4,5)P3 levels, Akt activation, actin remodeling, and cell migration [PMID:21712384], and it binds RAF-1 to additionally drive RAF/MEK/ERK signaling [PMID:37107587]. BAG4 abundance is set by post-translational control: USP14 stabilizes BAG4 through K48-deubiquitination at K403, and stabilized BAG4 blocks Parkin recruitment to damaged mitochondria to suppress mitophagy [PMID:40316942]. BAG4 also associates with Hsp70 at the plasma membrane of tumor cells, where its overexpression confers protection against radiation-induced G2/M arrest [PMID:15592361].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0044183 protein folding chaperone, GO:0098772 molecular function regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005829 cytosol, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System, R-HSA-9612973 Autophagy
- **partners:** HSPA8, HSPA1A, TNFRSF1A, INPP5K, INPP5D, INPPL1, RAF1, USP14
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | The BAG domain (BD) of BAG4/SODD was structurally determined by multidimensional NMR to be a three-helix bundle approximately one-third shorter than the BAG1 BD, representing a minimal functional fragment capable of binding Hsc70 and modulating its chaperone activity. This defines BAG4/SODD as founding a structural subfamily with BAG3 and BAG5, distinct from BAG1. | PMID:12058034 | The Journal of biological chemistry |
| 2003 | High | SODD-deficient mice and cells show accelerated TNF-induced NF-κB activation and larger cytokine responses to TNF challenge, while TNF-induced JNK activity is slightly repressed and apoptotic signaling is not hyperresponsive, establishing SODD as a negative regulator of the TNFR1 inflammatory signaling pathway but not of the apoptotic arm. | PMID:12748303 | Molecular and cellular biology |
| 2005 | Medium | BAG4/SODD co-localizes with Hsp70 not only in the cytosol but also on the plasma membrane of tumor cells, as confirmed by two-parameter flow cytometry and immunoprecipitation. Overexpression of BAG4 elevates membrane Hsp70 levels and protects cells against radiation-induced G2/M arrest and growth inhibition, but membrane BAG4 itself is not a recognition target for NK cell cytotoxicity (Hsp70 is). | PMID:15592361 | Cell death and differentiation |
| 2003 | Medium | Stable overexpression of SODD/BAG4 in HeLa cells reduces cellular sensitivity not only to TNFα (via TNFR1) but also to CD95 ligand, indicating that SODD modulates the CD95 apoptotic pathway in addition to TNFR1. Overexpression also elevated protein levels of both TNFR1 and CD95 receptors and altered BAG1 expression. | PMID:12706861 | Cancer letters |
| 2011 | High | SODD/BAG4 forms a complex with inositol 5-phosphatases SKIP, SHIP1, and SHIP2; interaction with SKIP inhibits its PI(3,4,5)P3 5-phosphatase catalytic activity, thereby enhancing PI(3,4,5)P3-effector recruitment to the plasma membrane and Akt activation. SODD-deficient MEFs show reduced Akt phosphorylation (Ser473 and Thr308) after EGF stimulation with increased SKIP activity, decreased F-actin stress fibers, lamellipodia, and focal adhesion complexity, rescued by constitutively active Akt1. SODD-deficient macrophages show reduced cell migration. | PMID:21712384 | The Journal of biological chemistry |
| 2023 | Medium | SODD/BAG4 binds RAF-1 (confirmed by co-immunoprecipitation) in lung cancer cells, and SODD knockout reduces phosphorylation of AKT, RAF-1, and ERK-1, while SODD overexpression increases AKT phosphorylation, placing SODD as an activator of both the PI3K/PDK1/AKT and RAF/MEK/ERK signaling pathways. SODD knockout also reduces PDK1 protein expression. | PMID:37107587 | Genes |
| 2025 | Medium | Mycobacterial PknG, secreted into macrophages upon S-nitrosylation at Cys109, phosphorylates host SODD at Thr405. Phosphorylated SODD irreversibly binds the TNFR1 death domain, preventing Caspase-8 activation and extrinsic apoptosis in infected macrophages, thereby promoting mycobacterial survival. | PMID:40035756 | Proceedings of the National Academy of Sciences of the United States of America |
| 2025 | Medium | USP14 deubiquitinates BAG4 at K403 via K48-linked deubiquitination, stabilizing BAG4 protein levels. Stabilized BAG4 prevents Parkin recruitment to damaged mitochondria, thereby inhibiting mitophagy in microsatellite instability-high colorectal cancer cells. | PMID:40316942 | Molecular medicine |
| 2017 | Low | SODD overexpression in colorectal cancer cells enhances glucose uptake and GLUT1 expression via AKT phosphorylation upregulation, and inhibition of either GLUT1 or AKT reverses SODD-induced glucose uptake enhancement. | PMID:29087604 | Cell biology international |
| 2012 | Medium | miR-26a directly represses BAG4/SODD expression through a binding site in the SODD 3'UTR (luciferase reporter assay), and siRNA knockdown of SODD induces apoptosis in most miR-26a-sensitive melanoma cell lines, establishing SODD as a functionally important anti-apoptotic target of miR-26a in melanoma. | PMID:23190898 | The Journal of investigative dermatology |

## Citations

- PMID:12058034
- PMID:12706861
- PMID:12748303
- PMID:15592361
- PMID:21712384
- PMID:23190898
- PMID:29087604
- PMID:37107587
- PMID:40035756
- PMID:40316942
