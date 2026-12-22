---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/LTB4R
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: Q15722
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

# Affinage mechanistic annotation for LTB4R (human)

## Current model (mechanistic narrative)

LTB4R (BLTR/BLT1/LTB4R1) is a cell-surface, seven-transmembrane G protein-coupled receptor that serves as the primary high-affinity receptor for leukotriene B4 and acts as a master controller of leukocyte recruitment in inflammation [PMID:10934232, PMID:10438511]. Targeted disruption of the receptor in mice abolishes LTB4-induced calcium flux, chemotaxis, and firm leukocyte adhesion to endothelium, and impairs eosinophil recruitment to inflamed tissue in vivo, establishing it as the non-redundant receptor for these proinflammatory responses [PMID:10934232]. Its ligand pharmacology is distinct from that of the nuclear receptor PPARalpha, and despite an early alias (p2y7), it does not respond to nucleotides and is not a P2Y purinergic receptor [PMID:10438511, PMID:9207227]. Beyond acute inflammation, the LTB4/LTB4R1 axis recruits and activates adipose B2 lymphocytes to drive high-fat-diet-induced insulin resistance [PMID:28192375], and the receptor couples to pro-survival AKT/mTOR signaling in cancer contexts, where its activity downstream of ALOX5 promotes proliferation, migration, and survival and modulates therapeutic sensitivity [PMID:39905783, PMID:36429034]. Receptor expression is constrained at the transcriptional level: Bach2 directly represses Ltb4r1 transcription and competes with JunB at AP-1 motifs, linking receptor signaling to JunB/AP-1-dependent type 2 cytokine production and Tfh13 polarization [PMID:41950005], while miR-138-5p directly targets Ltb4r1 mRNA to limit receptor abundance [PMID:33509010].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0048018 receptor ligand activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-168256 Immune System, R-HSA-162582 Signal Transduction
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2000 | High | BLTR (LTB4R) is the sole receptor responsible for LTB4-mediated leukocyte calcium flux, chemotaxis, and firm adhesion to endothelium in vivo, as demonstrated by targeted gene disruption of BLTR in mice, which abolished all these LTB4-induced responses. | PMID:10934232 | The Journal of experimental medicine |
| 2000 | High | LTB4 and BLTR (LTB4R) play an important role in the recruitment and/or retention of eosinophils to the inflamed peritoneum in vivo, a function not fully redundant with other chemoattractant-receptor pairs despite apparent in vitro redundancy. | PMID:10934232 | The Journal of experimental medicine |
| 1999 | Medium | BLTR (LTB4R) is a cell surface G protein-coupled receptor for LTB4 that mediates proinflammatory events such as chemotaxis and chemokinesis, and its activity can be modulated by synthetic agonists and antagonists that are distinct from those acting on the nuclear receptor PPARalpha. | PMID:10438511 | The Journal of biological chemistry |
| 1997 | High | The p2y7 receptor (LTB4R/BLTR alias) expressed at the cell surface in 1321N1 cells does not respond to nucleotides (ATP, UTP, ADP, UDP, dATPαS): no phospholipase C or adenylyl cyclase activation was detected, indicating LTB4R is NOT a P2Y purinergic receptor. | PMID:9207227 | Biochemical and biophysical research communications |
| 2017 | High | LTB4R1 (LTB4R) signaling mediates recruitment and activation of adipose tissue B2 lymphocytes (ATB2) in obese mice, and this pathway contributes to high-fat diet-induced insulin resistance; adoptive transfer of ATB2 cells restored insulin resistance in B cell-deficient recipients in an LTB4/LTB4R1-dependent manner. | PMID:28192375 | The Journal of clinical investigation |
| 2025 | Medium | BLTR (LTB4R) antagonism with LY293111 suppresses AKT phosphorylation downstream of the ALOX5-BLTR signaling axis in CML cells, enhancing TKI sensitivity; this places LTB4R upstream of AKT in a pathway activated by ASXL1-mutant-driven ALOX5 overexpression. | PMID:39905783 | Cancer science |
| 2022 | Medium | LTB4R knockdown inhibits proliferation, migration, and invasion of renal clear cell carcinoma cells and promotes apoptosis, while LTB4R overexpression has opposite effects; LTB4R regulates cell proliferation and apoptosis through modulation of AKT/mTOR signaling pathway phosphorylation. | PMID:36429034 | Cells |
| 2026 | Medium | Bach2 directly suppresses Ltb4r1 (LTB4R) transcription and antagonizes JunB activity by competing for the AP-1 motif at type 2 cytokine loci; upon allergen rechallenge, IgE-mediated LTB4 release activates Ltb4r1 signaling to enhance JunB-dependent expression of IL-4 and IL-13 and amplify Tfh13 polarization. | PMID:41950005 | Cell reports |
| 2021 | Medium | miR-138-5p directly targets Ltb4r1 (LTB4R) mRNA as confirmed by luciferase reporter assay; dexmedetomidine upregulates miR-138-5p and downregulates Ltb4r1, improving cardiac function and reducing ventricular remodeling in myocardial ischemia-reperfusion injury mice. | PMID:33509010 | Cell cycle (Georgetown, Tex.) |

## Citations

- PMID:10438511
- PMID:10934232
- PMID:28192375
- PMID:33509010
- PMID:36429034
- PMID:39905783
- PMID:41950005
- PMID:9207227
