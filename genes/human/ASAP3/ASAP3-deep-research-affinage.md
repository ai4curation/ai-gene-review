---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ASAP3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8TDY4
self_evaluation_pairwise: 
faith_pct: 80.0
n_discoveries: 9
citation_count: 7
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ASAP3 (human)

## Current model (mechanistic narrative)

ASAP3 is an ArfGAP that couples phosphoinositide-regulated Arf GTPase inactivation to actin cytoskeletal remodeling, cell migration, and invasion [PMID:18400762]. In vitro it hydrolyzes GTP on Arf1, Arf5, and Arf6, with its PH domain stimulating catalysis more than 100-fold and PI(4,5)P2 further enhancing activity, establishing it as a phosphoinositide-responsive GAP [PMID:18400762]. ASAP3 localizes to focal adhesions and circular dorsal ruffles, and its depletion reduces actin stress fibers and phosphomyosin while slowing migration and invasion in a manner non-redundant with the related ASAP1 [PMID:18400762]; loss of ASAP3 also destabilizes γ-actin-1 (ACTG1) and down-regulates Rho, CDC42, and Rac1, linking it to broader cytoskeletal GTPase signaling [PMID:24284654, PMID:29348842]. In vivo, conditional knockout in parietal cells elevates GTP-Arf6, causes microvillar elongation and stacking, and reduces gastric acid secretion, a phenotype recapitulated by the inhibitor QS11 [PMID:29263912]. ASAP3 expression is controlled at two levels: HIF-1α binds hypoxia response elements in its promoter to induce expression and drive tumor progression [PMID:31410024], while miR-143-3p targets its mRNA to suppress ASAP3 and attenuate migration and invasion [PMID:30536996].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0098772 molecular function regulator activity, GO:0008289 lipid binding
- **localization:** GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-162582 Signal Transduction
- **partners:** ARF6, ARF1, ARF5
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2008 | High | ASAP3 is an ArfGAP that uses Arf1, Arf5, and Arf6 as substrates in vitro; its pleckstrin homology (PH) domain stimulates catalytic activity by more than 100-fold and catalysis is further stimulated by phosphatidylinositol 4,5-bisphosphate. | PMID:18400762 | The Journal of Biological Chemistry |
| 2008 | Medium | ASAP3 localizes to focal adhesions and circular dorsal ruffles but, unlike the related ASAP1, does not localize to invadopodia or podosomes. | PMID:18400762 | The Journal of Biological Chemistry |
| 2008 | High | Knockdown of ASAP3 reduces actin stress fibers, decreases phosphomyosin levels, and slows cell migration and invasion in mammary carcinoma cells; knockdown of ASAP1 had no effect on migration or invasion, demonstrating a non-redundant role for ASAP3. | PMID:18400762 | The Journal of Biological Chemistry |
| 2004 | Medium | DDEFL1 (ASAP3) encodes a 903-amino acid protein with an ArfGAP domain and two ankyrin repeats, sharing 46% homology with DDEF/ASAP1; gene transfer of DDEFL1 promoted proliferation of cells lacking endogenous expression, and antisense oligonucleotide reduction of DDEFL1 inhibited growth of SNU475 HCC cells. | PMID:14654939 | International Journal of Oncology |
| 2013 | Medium | Loss of ASAP3 destabilizes the cytoskeletal protein γ-actin-1 (ACTG1), linking ASAP3 to cytoskeletal maintenance and suppression of cell migration/invasion. | PMID:24284654 | Molecular Medicine Reports |
| 2017 | High | Conditional knockout of ASAP3 in mice causes elongation and stacking of microvilli in parietal cells associated with elevated GTP-bound Arf6, and substantially decreases gastric acid secretion; the small molecule QS11, an ASAP3 inhibitor, recapitulates this reduction in gastric acidity in vivo. | PMID:29263912 | Signal Transduction and Targeted Therapy |
| 2017 | Medium | DDEFL1 (ASAP3) knockdown in breast cancer cells down-regulates Rho, CDC42, and Rac1 mRNA and protein, providing a functional linkage between ASAP3/DDEFL1 and Rho GTPase signaling pathways. | PMID:29348842 | Oncotarget |
| 2019 | High | ASAP3 is a direct transcriptional target of HIF-1α: HIF-1α binds directly to hypoxia response elements (HRE1 and/or HRE2) in the ASAP3 promoter under hypoxic conditions, inducing ASAP3 expression that drives migration, invasion, and tumor progression. | PMID:31410024 | OncoTargets and Therapy |
| 2019 | Medium | miR-143-3p directly targets ASAP3 mRNA; miR-143-3p mimics significantly reduced ASAP3 protein levels and attenuated cancer cell migration and invasion; ASAP3 knockdown alone recapitulated the anti-metastatic effect. | PMID:30536996 | Cancer Science |

## Citations

- PMID:14654939
- PMID:18400762
- PMID:24284654
- PMID:29263912
- PMID:29348842
- PMID:30536996
- PMID:31410024
