---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ST6GALNAC4
affinage_run_date: 2026-06-10T07:46:41
uniprot_accession: Q9H4F1
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for ST6GALNAC4 (human)

## Current model (mechanistic narrative)

ST6GALNAC4 is an α2,6-sialyltransferase that synthesizes the disialyl-T antigen (Neu5Acα2-3Galβ1-3[Neu5Acα2-6]GalNAcα1-O-Ser/Thr) on mucin-type O-glycoproteins, building the glycotope recognized by Siglec-7 [PMID:35711441, PMID:34939113]. Its direct enzymatic activity has been confirmed in reconstituted heterologous systems, where it efficiently sialylates the T antigen on O-glycoproteins, and exploited as a site-specific tool to label ST-antigen-modified proteins, establishing its substrate specificity [PMID:34939113, PMID:41889732]. In cancer, ST6GALNAC4 expression is driven by the MYC oncogene, and the disialyl-T product it generates engages macrophage Siglec-E/Siglec-7 to act as a 'don't eat me' signal that blocks phagocytic clearance, with CD162 and CD45 identified as major carrier proteins [PMID:35711441, PMID:36897988]. Conversely, reduced ST6GALNAC4 activity leaves the underlying Thomsen-Friedenreich (T) antigen exposed, promoting galectin-3-mediated adhesion in the metastatic niche [PMID:25421439], and in hepatocellular carcinoma the enzyme additionally drives aberrant TGFBR2 glycosylation that elevates TGFBR2 levels and activates TGF-β signaling [PMID:37381011]. In vivo, ST6GALNAC4 acts redundantly with ST6GALNAC3 to maintain disialyl-T on podoplanin in lymph node, a modification required for high endothelial venule integrity [PMID:37386100].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-168256 Immune System
- **partners:** ST6GALNAC3
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2014 | Medium | Reduced St6GalNAc4 glycosyltransferase activity in metastatic cancer cells inhibits further glycosylation of the Thomsen-Friedenreich antigen, elevating surface TF-antigen presentation and promoting adhesion to galectin-3 in the metastatic niche. | PMID:25421439 | Cancer discovery |
| 2015 | Low | miR-4299 directly targets ST6GALNAC4 mRNA, and altered ST6GALNAC4 expression levels correspond to invasive phenotypes of follicular thyroid carcinoma cells both in vitro and in vivo. | PMID:26715099 | IUBMB life |
| 2022 | Medium | Human ST6GalNAc4 is enzymatically active in vivo when expressed in E. coli and efficiently transfers sialic acid to produce disialylated T-antigen glycans on mucin-type O-glycoproteins (human interferon α2b and human growth hormone), outperforming some bacterial sialyltransferases. | PMID:34939113 | Glycobiology |
| 2023 | High | ST6GALNAC4 (St6galnac4) is responsible for the biosynthesis of disialyl-T (Neu5Acα2-3Galβ1-3[Neu5Acα2-6]GalNAcα1-), the glycotope recognized by Siglec-7; gene knockout experiments in CLL B cells confirmed ST6GalNAc-IV as the specific sialyltransferase required for this structure, and CD162 and CD45 were identified as its major carrier proteins. | PMID:35711441 | Frontiers in immunology |
| 2023 | High | The MYC oncogene causally regulates expression of St6galnac4, which synthesizes the disialyl-T glycan; disialyl-T functions as a 'don't eat me' signal by engaging macrophage Siglec-E (mice) or human Siglec-7, thereby preventing cancer cell phagocytic clearance. | PMID:36897988 | Proceedings of the National Academy of Sciences of the United States of America |
| 2023 | High | Both St6galnac3 and St6galnac4 are required in vivo for disialyl-T synthesis on podoplanin in lymph node; double knockout of St6galnac3 and St6galnac4 in mice abolishes MALII lectin reactivity on podoplanin and causes structural disruption of high endothelial venules (reduced VE-cadherin surface expression), leading to spontaneous lymph node hemorrhage. | PMID:37386100 | Scientific reports |
| 2023 | Medium | ST6GALNAC4 promotes hepatocellular carcinoma progression by inducing abnormal glycosylation of TGFBR2, resulting in elevated TGFBR2 protein levels and increased TGF-β pathway activation; ST6GALNAC4 also exerts immunosuppressive function through T antigen–galectin-3+ TAMs axis. | PMID:37381011 | Journal of translational medicine |
| 2026 | Medium | ST6GalNAc4 was used as a specific enzymatic tool to introduce a temperature-sensitive CMP-Neu5Ac probe onto ST antigen (Neu5Acα2-3Galβ1-3GalNAc on Ser/Thr), enabling site-specific glycoproteomics of ST antigen-modified proteins in breast cancer cell lines, confirming the enzyme's specificity for this substrate in a one-pot chemoenzymatic reaction. | PMID:41889732 | JACS Au |

## Citations

- PMID:25421439
- PMID:26715099
- PMID:34939113
- PMID:35711441
- PMID:36897988
- PMID:37381011
- PMID:37386100
- PMID:41889732
