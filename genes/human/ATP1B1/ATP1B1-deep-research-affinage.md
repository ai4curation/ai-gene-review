---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP1B1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: P05026
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 9
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP1B1 (human)

## Current model (mechanistic narrative)

ATP1B1 encodes the β1 subunit of the Na+/K+-ATPase and additionally operates as a positive regulator of antiviral innate immunity. Its expression is induced by both DNA and RNA virus infection, whereupon it binds TRAF3 and TRAF6 and potentiates their ubiquitination to drive TAK1 and TBK1 phosphorylation, amplifying type I interferon and proinflammatory cytokine output and restricting viral replication [PMID:34011520]. A core arm of this activity is stabilization of TRAF6: ATP1B1 suppresses K48-linked ubiquitination of TRAF6 to sustain NF-κB-dependent inflammatory signaling, a function targeted by the viral protein PRRSV nsp6, which competes for ATP1B1 at residue Leu3 to disrupt the ATP1B1–TRAF6 complex and promote TRAF6 proteasomal degradation [PMID:41252779]. Beyond immunity, ATP1B1 physically interacts with DCF1 through asparagine 266, and this interaction in astrocytes modulates structural plasticity and glutamate release via P38 signaling [PMID:29337145]. ATP1B1 expression is controlled at multiple levels, including promoter hypermethylation that silences it in renal cell carcinoma downstream of VHL loss [PMID:24452105] and a 3'UTR T-rich polymorphism that governs alternative polyadenylation in human kidney [PMID:24098465]. Overexpression raises ATPase activity and suppresses proliferation of gastric carcinoma cells [PMID:18630675], but a unified link between its pump function and its signaling roles has not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** TRAF3, TRAF6, DCF1, STAT1, HSP90AB1, HSPA8
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2021 | Medium | ATP1B1 expression is induced by DNA and RNA virus infections. Upon viral infection, ATP1B1 interacts with TRAF3 and TRAF6 and potentiates their ubiquitination, leading to increased phosphorylation of downstream molecules TAK1 and TBK1, thereby enhancing IFN and proinflammatory cytokine production and inhibiting viral replication. Knockdown of ATP1B1 by shRNA had the opposite effects. | PMID:34011520 | Journal of immunology |
| 2025 | Medium | PRRSV nsp6 competitively interacts with ATP1B1 at residue Leu3 and impairs the ATP1B1-TRAF6 complex. ATP1B1 stabilizes TRAF6 protein levels by downregulating K48-linked ubiquitination of TRAF6, thereby triggering NF-κB signaling and inflammatory response. PRRSV nsp6 disrupts this complex, leading to TRAF6 proteasomal degradation and compromised antiviral innate immunity. | PMID:41252779 | Veterinary microbiology |
| 2018 | Medium | ATP1B1 physically interacts with DCF1 (dendritic cell factor 1), with asparagine residue 266 of ATP1B1 required for this interaction. DCF1 knockout in mice results in upregulation of ATP1B1 in the hippocampus. The DCF1-ATP1B1 interaction in astrocytes impairs their structural plasticity and influences glutamate release via the P38 signaling pathway. | PMID:29337145 | Experimental neurology |
| 2011 | Low | HCMV UL136 protein interacts with ATP1B1 (the β1 subunit of Na+/K+-ATPase), identified by yeast two-hybrid screening and confirmed by in vitro pull-down assay and immunofluorescent co-localization at cell membranes. | PMID:22030864 | Brazilian journal of medical and biological research |
| 2013 | Medium | A multi-allelic T-rich sequence (TRS) in the 3'UTR of ATP1B1, located downstream of the proximal polyadenylation signal (A2), regulates alternative polyadenylation. In vitro, the T12GT3GT6 allele increases polyadenylation at the A2 site compared to the T23 allele. In human kidneys, the T12GT3GT6 allele is associated with higher relative abundance of A2-polyadenylated ATP1B1 mRNA. | PMID:24098465 | PloS one |
| 2014 | Medium | The ATP1B1 promoter is epigenetically silenced by hypermethylation in renal cell carcinoma. Knockdown of the VHL tumor suppressor gene in RCC cell lines results in enhanced ATP1B1 promoter hypermethylation accompanied by reduced NaK-β1 protein expression. Treatment with the demethylating agent 5-Aza-2'-deoxycytidine rescued ATP1B1 mRNA and protein expression. | PMID:24452105 | Epigenetics |
| 2024 | Low | Co-immunoprecipitation mass spectrometry identified 159 proteins interacting with ATP1B1 in A549 alveolar epithelial cells. Key candidate interactors confirmed by parallel reaction monitoring include HSP90AB1, EIF4A1, TUBB4B, HSPA8, STAT1, and PLEC, suggesting ATP1B1 participates in protein translation, posttranslational processing, and function regulation in alveolar epithelial cells. | PMID:38912441 | Heliyon |
| 2025 | Low | A mRNA-delivered peptide degrader selectively eliminates the oncogenic fusion ATP1B1::PRKACA (found in fibrolamellar carcinoma and related tumors) without affecting native PRKACA, with lethality to FLC tumor cells in a preclinical model. Degradation specificity was attributed to structural properties of the fusion protein. | — | bioRxiv |
| 2008 | Low | Overexpression of ATP1B1 in gastric adenocarcinoma SGC-7901 cells via pEGFP-ATP1B1 transfection increased ATP1B1 mRNA expression and ATPase activity, and inhibited cell proliferation compared to controls. | PMID:18630675 | Journal of Sichuan University Medical science edition |

## Citations

- PMID:18630675
- PMID:22030864
- PMID:24098465
- PMID:24452105
- PMID:29337145
- PMID:34011520
- PMID:38912441
- PMID:41252779
