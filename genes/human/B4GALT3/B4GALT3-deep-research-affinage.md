---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B4GALT3
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O60512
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

# Affinage mechanistic annotation for B4GALT3 (human)

## Current model (mechanistic narrative)

B4GALT3 is a Golgi-type UDP-galactose:beta-N-acetylglucosamine beta-1,4-galactosyltransferase that transfers galactose to terminal GlcNAc to build type II LacNAc (Galβ1-4GlcNAc) and poly-N-acetyllactosamine structures on N-glycans, an activity established by direct enzymatic assay of recombinant soluble enzyme [PMID:9405390] and confirmed at the cell surface by lectin binding [PMID:36632960]. In intact cells it acts in a protein- and site-specific manner, galactosylating selected glycoproteins distinctly from other B4GALT isoforms [PMID:30017654]. Its dominant characterized biological role is glycan-dependent control of integrin function: B4GALT3 modifies N-glycans on beta-1 integrin (ITGB1), with opposing outcomes across contexts — it reduces active beta-1 integrin and suppresses migration, invasion, and adhesion in colorectal cancer [PMID:24403309] and attenuates beta-1 integrin stability and FAK signaling to restrain trophoblast invasion [PMID:25659296], whereas in cervical cancer, hepatocellular carcinoma, and retinoblastoma it stabilizes beta-1 integrin to promote migration, invasion, EMT, FAK/MMP2 activation, and tumor progression [PMID:26987623, PMID:42157415, PMID:41866544]. B4GALT3 expression is regulated post-transcriptionally through its 3'UTR by miR-27a and miR-27b [PMID:26987623, PMID:37355744]. In immune cells, B4galt3 deficiency alters N-glycosylation of integrin alpha L (ITGAL) on CD8+ T cells, lowering the activation threshold, increasing FAK phosphorylation, and enhancing tumor infiltration [PMID:37901252]. Additional roles in hepatic lipid metabolism [PMID:37355744] and in multiple myeloma via Wnt/beta-catenin/GRP78-linked ER stress [PMID:40652559] have been reported. Beyond integrin glycosylation, the full substrate repertoire and structural basis of B4GALT3 catalysis have not been characterized in the available corpus.

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** *(none)*
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-162582 Signal Transduction, R-HSA-168256 Immune System
- **partners:** ITGB1, ITGAL
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | High | B4GALT3 (beta4Gal-T3) encodes a genuine UDP-galactose:beta-N-acetylglucosamine beta-1,4-galactosyltransferase; soluble secreted constructs expressed in the baculovirus system demonstrated enzymatic transfer of galactose to beta-N-acetylglucosamine acceptors. | PMID:9405390 | The Journal of biological chemistry |
| 2014 | Medium | B4GALT3 suppresses colorectal cancer cell migration, invasion, and adhesion by modifying N-glycan (poly-N-acetyllactosamine) on beta-1 integrin, reducing active beta-1 integrin levels and inhibiting downstream integrin signaling. | PMID:24403309 | Carcinogenesis |
| 2015 | Medium | B4GALT3 modifies glycans on beta-1 integrin in extravillous trophoblast cells, enhancing beta-1 integrin binding to laminin while attenuating beta-1 integrin stability and suppressing FAK signaling, thereby suppressing trophoblast invasion. | PMID:25659296 | Placenta |
| 2016 | Medium | B4GALT3 is upregulated by miR-27a in cervical cancer cells (miR-27a binds to B4GALT3 3'UTR and enhances its expression), and B4GALT3 promotes migration, invasion, and EMT by enhancing beta-1 integrin stability. | PMID:26987623 | Cancer letters |
| 2018 | Medium | In CHO cells, B4GALT3 (along with B4GALT2) contributes to N-glycan galactosylation of specific glycoproteins (erythropoietin and DAO-Fc fusions) in a protein- and site-specific manner, with contributions differing from those of B4GALT1. | PMID:30017654 | Journal of biotechnology |
| 2019 | Low | CMRBL lectin binding to cells was significantly increased after transfection of B4GALT3 into ZR-75-30 cells, confirming that B4GALT3 is the primary galactosyltransferase responsible for synthesizing type II LacNAc (Galβ1-4GlcNAc) on cell surfaces. | PMID:36632960 | International journal of biological macromolecules |
| 2023 | Medium | B4galt3 deficiency in mice leads to altered N-glycan modification of integrin alpha L (ITGAL) on CD8+ T cells, rendering them more susceptible to activation with increased downstream FAK phosphorylation, and resulting in enhanced CD8+ T cell infiltration into tumors. | PMID:37901252 | Frontiers in immunology |
| 2023 | Low | B4GALT3 is a direct target of miR-27b in hepatic cells; knockdown of B4GALT3 induces lipid accumulation, demonstrating a functional role for B4GALT3 in hepatic lipid metabolism downstream of miR-27b. | PMID:37355744 | Communications biology |
| 2025 | Low | B4GALT3 promotes HCC cell migration, invasion, and tumor progression by stabilizing ITGB1 (integrin beta-1) through glycosylation, activating downstream signaling; B4GALT3 in BMSCs-derived extracellular vesicles modulates NF-κB signaling to activate cancer-associated fibroblasts. | PMID:40186771 | Cell biology and toxicology |
| 2025 | Low | B4GALT3 knockdown in multiple myeloma cells reduces proliferation and invasion and increases apoptosis; mechanistic analysis indicates B4GALT3 modulates MM cell behavior via the Wnt/beta-catenin/GRP78 pathway by regulating endoplasmic reticulum stress. | PMID:40652559 | Molecular carcinogenesis |
| 2026 | Medium | B4GALT3 promotes HCC cell proliferation, migration, and invasion by increasing ITGB1 (integrin beta-1) glycosylation, stabilizing its protein level, and activating downstream signaling and cell-cycle pathways. | PMID:42157415 | British journal of pharmacology |
| 2026 | Medium | B4GALT3 promotes retinoblastoma cell proliferation, fibronectin adhesion, and invasion by enhancing beta-1 integrin glycosylation, activating FAK signaling, and inducing MMP2 expression to disrupt retinal epithelial barriers. | PMID:41866544 | Cell death & disease |

## Citations

- PMID:24403309
- PMID:25659296
- PMID:26987623
- PMID:30017654
- PMID:36632960
- PMID:37355744
- PMID:37901252
- PMID:40186771
- PMID:40652559
- PMID:41866544
- PMID:42157415
- PMID:9405390
