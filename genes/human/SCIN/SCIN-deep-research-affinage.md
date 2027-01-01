---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SCIN
affinage_run_date: 2026-06-10T07:46:29
uniprot_accession: Q9Y6U3
self_evaluation_pairwise: win
faith_pct: 100.0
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

# Affinage mechanistic annotation for SCIN (human)

## Current model (mechanistic narrative)

SCIN (scinderin) is an actin-cytoskeleton regulatory protein that controls F-actin organization and, through it, cell proliferation, migration, and invasion across multiple cell types [PMID:24212916, PMID:37450577]. Its abundance is set post-translationally by the autophagy-lysosome pathway: PIK3C3 (VPS34) kinase activity drives SCIN turnover, and loss of PIK3C3 causes SCIN accumulation; the kinase also phosphorylates HDAC6 at S59, which then deacetylates accumulated SCIN at K189, leading to F-actin disassembly and disruption of Sertoli cell polarity [PMID:37450577]. SCIN is further constrained at the transcriptional level by RSRC2, which directly suppresses its expression in triple-negative breast cancer, and post-transcriptionally by miR-301a-5p and by the MEX3A/miR-3163 axis [PMID:34405002, PMID:35490173, PMID:38201443]. When SCIN is elevated it promotes proliferation, motility, and epithelial-mesenchymal transition through STAT3 and NF-κB signaling, whereas SCIN loss arrests cells in G0/G1 with upregulation of p21 and CDKN2A, linking its actin function to cell cycle control [PMID:24212916, PMID:25303873, PMID:34405002, PMID:35490173].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005856 cytoskeleton
- **pathway (Reactome):** R-HSA-1640170 Cell Cycle, R-HSA-9612973 Autophagy
- **partners:** HDAC6
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | Medium | Knockdown of SCIN (scinderin) in PC3 prostate cancer cells inhibits proliferation and colony formation, and induces G0/G1 cell cycle arrest with upregulation of p21Waf1/Cip1 and CDKN2A (p16Ink4A) and altered cyclin A2 expression, demonstrating SCIN's role in cell cycle progression. | PMID:24212916 | International journal of oncology |
| 2014 | Medium | Knockdown of SCIN in lung carcinoma cell lines A549 and H1299 inhibits proliferation and colony formation, induces G0/G1 arrest and sub-G1 accumulation, and alters expression of Cyclin B1, Cyclin D1, p21, and PARP, establishing SCIN's role in lung carcinoma cell proliferation and cell cycle regulation. | PMID:25303873 | Gene |
| 2023 | High | PIK3C3 (VPS34) kinase activity and autophagy regulation in Sertoli cells negatively regulates SCIN (scinderin): loss of PIK3C3 causes accumulation of SCIN via failure of autophagy-lysosome pathway degradation. HDAC6, phosphorylated at S59 by PIK3C3, deacetylates SCIN at K189 when it accumulates in PIK3C3-null Sertoli cells, leading to F-actin cytoskeleton disassembly and disruption of Sertoli cell polarity. | PMID:37450577 | Autophagy |
| 2021 | Medium | miR-301a-5p directly targets SCIN mRNA (validated by dual-luciferase reporter assay); knockdown of SCIN phenocopies miR-301a-5p overexpression by promoting gastric cancer cell proliferation and motility via STAT3 and NF-κB signaling and epithelial-mesenchymal transition. | PMID:34405002 | Journal of Cancer |
| 2022 | Medium | MEX3A promotes NPC progression via a miR-3163/SCIN axis: MEX3A depletion reduces SCIN expression, and SCIN depletion reverses MEX3A-driven oncogenic effects; NF-κB signaling inhibition reverses effects of both SCIN and MEX3A overexpression, placing SCIN downstream of MEX3A/miR-3163 and upstream of NF-κB signaling in NPC. | PMID:35490173 | Cell death & disease |
| 2023 | Medium | RSRC2 transcriptionally suppresses SCIN expression in triple-negative breast cancer cells; SCIN re-expression in RSRC2-overexpressing cells reverses the suppression of cell adhesion, proliferation, migration, and invasion caused by RSRC2, establishing SCIN as a direct downstream transcriptional target of RSRC2 that mediates TNBC cell functions. | PMID:38201443 | Cancers |
| 2025 | Low | PDGF-BB suppresses F-actin formation and chondrocyte dedifferentiation in osteoarthritis through oxygen-dependent regulation of HIF-1α/SCIN signaling and inhibition of the RhoA/ROCK pathway, placing SCIN downstream of HIF-1α in controlling F-actin cytoskeleton dynamics in chondrocytes. | PMID:41135736 | European journal of pharmacology |
| 2016 | Low | Genetic interaction analysis identified a statistically significant epistatic interaction between CDC42 and SCIN SNPs in melanoma Breslow thickness, consistent with their known opposing roles in actin cytoskeleton organization—CDC42 promotes actin polymerization while SCIN (scinderin) severs and caps F-actin. | PMID:27347659 | International journal of cancer |

## Citations

- PMID:24212916
- PMID:25303873
- PMID:27347659
- PMID:34405002
- PMID:35490173
- PMID:37450577
- PMID:38201443
- PMID:41135736
