---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/PLCL1
affinage_run_date: 2026-06-10T06:43:35
uniprot_accession: Q15111
self_evaluation_pairwise: win
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for PLCL1 (human)

## Current model (mechanistic narrative)

PLCL1 is a catalytically inactive phospholipase C-like protein that functions as an intracellular regulator of calcium and phosphoinositide-dependent signaling. It lacks PLC enzymatic activity because two residues essential for catalysis (His356 and Tyr552) are substituted, yet its PH domain binds strongly to PI(4,5)P2 and Ins(1,4,5)P3, and it localizes predominantly to perinuclear regions including the endoplasmic reticulum [PMID:10581172]. Through IP3 binding it acts as an intrinsic regulator of calcium dynamics, setting basal intracellular calcium levels and calcium-responsive immediate-early gene induction in the most quiescent hematopoietic stem cell subset [PMID:bio_10.1101_2025.09.15.674672]. The mouse ortholog acts as a negative regulator of PI3K-AKT signaling, restraining AKT-driven MST2 phosphorylation and nuclear translocation of the pro-fibrotic Hippo effector YAP, thereby limiting TGF-β1-induced fibroblast activation and organ fibrosis [PMID:41680862]. In renal cell carcinoma, PLCL1 acts as a tumor suppressor: it stabilizes UCP1 protein by reducing its ubiquitination to promote lipid browning [PMID:31131187], and engages the AMPK/mTOR pathway via interaction with DEPP to initiate autophagy and apoptosis [PMID:37801481]. Its expression is repressed by RUNX1, a repression relieved by LCOR-RUNX1 interaction [PMID:40083699]. PLCL1 also promotes inflammatory and pyroptotic cell-death programs, driving NLRP3 inflammasome-dependent cytokine production in synoviocytes [PMID:35820936] and mediating pyroptosis in cervical cancer cells [PMID:39300709].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008289 lipid binding, GO:0098772 molecular function regulator activity
- **localization:** GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-9612973 Autophagy, R-HSA-5357801 Programmed Cell Death
- **partners:** DEPP
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | PLC-L (PLCL1) lacks PLC catalytic activity due to replacement of two amino acids essential for phospholipase C activity (His356 and Tyr552 replaced by Thr and Phe in the X and Y domains). Its PH domain binds strongly to PI(4,5)P2 and Ins(1,4,5)P3, and moderately to PI(4)P and PI(3,4,5)P3. The protein localizes predominantly to perinuclear areas including the endoplasmic reticulum in multiple cell lines. | PMID:10581172 | Biochemical and biophysical research communications |
| 2008 | Low | PLCL1 genetic variants are associated with hip bone size variation in females, with biological support from the previously demonstrated ability of the PLCL1 protein to inhibit IP3 (inositol 1,4,5-trisphosphate)-mediated calcium signaling, an important pathway for mechanical sensing of bone cells. | PMID:18776929 | PloS one |
| 2019 | Medium | Restoration of PLCL1 expression in clear cell renal cell carcinoma (ccRCC) cells represses tumor progression and reduces abnormal lipid accumulation via UCP1-mediated lipid browning. Mechanistically, PLCL1 improves the protein stability of UCP1 by influencing the level of protein ubiquitination. | PMID:31131187 | Advanced science (Weinheim, Baden-Wurttemberg, Germany) |
| 2022 | Medium | PLCL1 promotes inflammatory cytokine production (IL-6, IL-1β, CXCL8) in fibroblast-like synoviocytes (FLS) of rheumatoid arthritis via NLRP3 inflammasome activation. Silencing PLCL1 down-regulated these cytokines, overexpression up-regulated them, and specific NLRP3 inhibitor (INF39) counteracted the effects of PLCL1 overexpression. | PMID:35820936 | Advances in rheumatology (London, England) |
| 2023 | Medium | PLCL1 suppresses renal cell carcinoma (RCC) progression by activating the AMPK/mTOR pathway, interacting with decidual protein induced by progesterone (DEPP), initiating autophagy, and inducing apoptosis. Elevated PLCL1 decreased migration and invasion; knockdown reversed these changes. | PMID:37801481 | Aging |
| 2024 | Medium | In cervical cancer cells, PLCL1 mediates pyroptosis downstream of the RBPMS-AS1/miR-19a-3p axis. miR-19a-3p targets PLCL1 and suppresses its expression; RBPMS-AS1 sponges miR-19a-3p to increase PLCL1 levels, which enhances pyroptosis-related protein expression (IL-1β, caspase-1, GSDMD N-terminal) and restrains cancer cell proliferation and EMT. | PMID:39300709 | Biotechnology and applied biochemistry |
| 2025 | Medium | LCOR interacts with the transcription factor RUNX1 (a transcriptional repressor of PLCL1) to relieve RUNX1-mediated repression of PLCL1, leading to increased PLCL1 expression. PLCL1 in turn inhibits tumor progression and lipid accumulation in ccRCC through UCP1-mediated lipid browning and by activating p38 phosphorylation to facilitate apoptosis. | PMID:40083699 | International journal of biological sciences |
| 2025 | Medium | Plcl1 (mouse ortholog of PLCL1) is selectively enriched in the most quiescent hematopoietic stem cell (HSC) subset and functions as an intrinsic regulator of calcium dynamics. Plcl1 binds IP3 (inositol 1,4,5-trisphosphate) and its loss reduces basal intracellular calcium levels in HSCs, skews HSC compartment toward CD41+ subsets, accelerates platelet rebound and megakaryocyte progenitor expansion under acute stress, and exacerbates aging-associated myeloid skewing and impaired competitive reconstitution. These changes are accompanied by diminished induction of calcium-responsive immediate-early genes. | PMID:bio_10.1101_2025.09.15.674672 | bioRxiv |
| 2026 | High | PRIP/PLCL (the mouse ortholog of human PLCL1) acts as a negative regulator of PI3K-AKT signaling. PRIP deficiency enhances AKT activation, promotes MST2 phosphorylation at Thr117, facilitates nuclear translocation of YAP (a pro-fibrotic Hippo pathway effector), and accelerates TGF-β1-induced fibroblast activation and organ fibrosis (kidney and heart) in mice. | PMID:41680862 | Cell communication and signaling : CCS |

## Citations

- PMID:10581172
- PMID:18776929
- PMID:31131187
- PMID:35820936
- PMID:37801481
- PMID:39300709
- PMID:40083699
- PMID:41680862
- PMID:bio_10.1101_2025.09.15.674672
