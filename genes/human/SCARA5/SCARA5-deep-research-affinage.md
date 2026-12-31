---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SCARA5
affinage_run_date: 2026-06-10T07:46:29
uniprot_accession: Q6ZMJ2
self_evaluation_pairwise: win
n_discoveries: 19
citation_count: 19
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SCARA5 (human)

## Current model (mechanistic narrative)

SCARA5 is a type II transmembrane homotrimeric class A scavenger receptor that functions principally as an endocytic receptor mediating iron homeostasis, innate immunity, and tumor suppression [PMID:16407294]. Its founding role is as a ferritin (L-ferritin) receptor that binds serum ferritin at the cell surface and internalizes it to deliver iron independently of the transferrin/TfR1 pathway [PMID:19154717], an activity later shown to support ferritin transcytosis across the blood-retinal barrier on endothelial cells [PMID:25259650]. Beyond ferritin, SCARA5 acts as an adhesive and endocytic receptor for von Willebrand factor and the VWF-FVIII complex, internalizing them into early endosomes in podocytes and splenic littoral endothelium [PMID:31126000], and it clears the inflammatory mediator HMGB1 into lysosomes to dampen inflammatory signaling [PMID:27647835]. As a tumor suppressor, SCARA5 physically associates with FAK and restrains the FAK-Src-p130Cas cascade, limiting MMP9 activation, invasion, and metastasis [PMID:20038795]. SCARA5 also drives ferroptosis: it binds ferritin light chain (FTL) and promotes autophagic ferritin degradation to raise intracellular Fe2+ and lipid ROS [PMID:36513999, PMID:39954713], and it interacts with GPX4 to reduce its expression, sensitizing cells to ferroptosis [PMID:41270385]. SCARA5 transcription is directly repressed by Snail1 binding to promoter E-boxes during TGF-β1-induced EMT, in concert with DNMT1 [PMID:24061576], and is suppressed downstream of β-catenin/TCF4 signaling [PMID:30249289].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0038024 cargo receptor activity, GO:0098631 cell adhesion mediator activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-5357801 Programmed Cell Death, R-HSA-168256 Immune System, R-HSA-5653656 Vesicle-mediated transport, R-HSA-109582 Hemostasis
- **partners:** FAK, FTL, GPX4, VWF, HMGB1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | SCARA5 is a type II transmembrane protein that assembles as a homotrimer at the plasma membrane. It contains C-terminal intracellular, transmembrane, extracellular spacer, collagenous, and N-terminal scavenger receptor cysteine-rich (SRCR) domains. SCARA5-transfected cells bound E. coli and S. aureus in a polyanionic-inhibitable manner but could not endocytose acetylated or oxidized LDL, distinguishing it from SR-A1/II and MARCO. | PMID:16407294 | The Journal of biological chemistry |
| 2009 | High | SCARA5 is a ferritin receptor that binds serum ferritin at the cell surface and mediates its endocytosis, resulting in intracellular iron delivery independent of the transferrin/TfR1 pathway. This was demonstrated in kidney capsule cells during organogenesis. | PMID:19154717 | Developmental cell |
| 2009 | High | SCARA5 physically associates with focal adhesion kinase (FAK) and inhibits the tyrosine phosphorylation cascade of the FAK-Src-p130Cas signaling pathway. Silencing SCARA5 increased phosphorylation of FAK, Src, and p130Cas, and activated MMP9, promoting HCC cell invasion and metastasis. | PMID:20038795 | The Journal of clinical investigation |
| 2013 | High | Snail1 directly represses SCARA5 transcription by binding to E-box elements in the SCARA5 promoter, and this repression is required for TGF-β1-induced EMT-associated cell migration in A549 lung carcinoma cells. DNA methyltransferase 1 (DNMT1) was found to be physically associated with Snail1 to silence SCARA5 expression via a DNA methylation-independent mechanism. | PMID:24061576 | Oncogenesis |
| 2014 | Medium | SCARA5 (Scara5) expressed on retinal endothelial cells acts as a receptor for L-ferritin, mediating ferritin transcytosis across the blood-retinal barrier. Intravenously injected ferritin crossed the blood-retinal barrier by binding to Scara5 on endothelial cells. | PMID:25259650 | PloS one |
| 2016 | Medium | SCARA5 acts as an endocytic receptor for HMGB1 in fish (pufferfish/zebrafish) models. SCARA5 associates with HMGB1 through the A and B boxes of HMGB1, depending on the redox state of cysteine residues (T box inhibits the association). SCARA5 mediates endocytosis of HMGB1 into lysosomes and negatively regulates HMGB1-mediated inflammatory signaling by clearing the HMGB1 mediator. | PMID:27647835 | Journal of immunology |
| 2016 | Medium | SCARA5 knockdown in vascular smooth muscle cells (HASMCs) inhibited PDGF-BB-induced proliferation and migration by suppressing phosphorylation of PDGFRβ, AKT, and ERK1/2, placing SCARA5 as a positive regulator within the PDGF signaling pathway in VSMCs. | PMID:27035566 | Molecular medicine reports |
| 2016 | Low | Rock2 (ROCK2 kinase) decreases SCARA5 expression in renal cell carcinoma via the β-catenin/TCF4 pathway. Rock2 knockdown increased SCARA5 expression and suppressed RCC cell proliferation, establishing a Rock2-β-catenin/TCF4-SCARA5 regulatory axis. | PMID:27793664 | Biochemical and biophysical research communications |
| 2017 | Medium | SCARA5 plays a role in adipocyte lineage commitment and differentiation of mesenchymal stem cells. RNAi-mediated knockdown of SCARA5 inhibited adipogenic potential of preadipocyte A33 cells, while overexpression enhanced adipocyte differentiation in C3H10T1/2 pluripotent stem cells. The FAK and ERK signaling pathways were found to be associated with SCARA5-mediated adipocyte commitment. Glucocorticoids induced SCARA5 expression through glucocorticoid response elements (GRE) in the SCARA5 promoter. | PMID:29093466 | Scientific reports |
| 2017 | Low | CSN5 (COP9 signalosome subunit 5 / E3 ubiquitin ligase) decreases β-catenin ubiquitination, leading to elevated β-catenin protein levels that suppress SCARA5 expression in HCC. CSN5 knockdown increased SCARA5 expression and inhibited HCC proliferation and metastasis in vitro and in vivo. | PMID:29189991 | Digestive diseases and sciences |
| 2018 | Medium | SPAG5 promotes HCC progression by downregulating SCARA5 expression through the β-catenin/TCF4 signaling pathway, specifically by modulating β-catenin degradation (reduced ubiquitination of β-catenin), which in turn suppresses SCARA5 transcription. | PMID:30249289 | Journal of experimental & clinical cancer research : CR |
| 2019 | High | Human SCARA5 is an adhesive and endocytic receptor for von Willebrand factor (VWF) and the VWF-FVIII complex, binding in a dose- and calcium-dependent manner. SCARA5-expressing HEK293T cells internalized VWF and VWF-FVIII into early endosomes. In human tissues, SCARA5 is expressed by kidney podocytes and splenic littoral endothelial cells lining the red pulp, where it colocalizes with VWF. SCARA5 deficiency had a modest influence on VWF half-life in vivo. | PMID:31126000 | Journal of thrombosis and haemostasis : JTH |
| 2021 | Medium | SCARA5 overexpression in NSCLC upregulates HSPA5, which inhibits FOXM1 expression, leading to G2/M cell cycle arrest. This pathway was identified by RNA sequencing and validated with luciferase-based gene reporter assay and western blot. | PMID:34150631 | Frontiers in oncology |
| 2022 | Medium | SCARA5 binds directly to ferritin light chain (FTL) and promotes intracellular Fe2+ accumulation, leading to ferroptosis in esophageal squamous cell carcinoma (ESCC) cells. Co-immunoprecipitation confirmed the SCARA5-FTL interaction; overexpression of SCARA5 induced mitochondrial morphology changes, ROS accumulation, and increased Fe2+ consistent with ferroptosis. | PMID:36513999 | BMC cancer |
| 2024 | Medium | SCARA5 was identified as an autoantigen target of a CSF-derived IgM antibody in multiple sclerosis patients. The IgM antibody bound SCARA5 on the cell surface and mediated antigen-dependent complement activation. Intrathecal injection of a SCARA5 antibody increased T cell infiltration in an EAE model. | PMID:38123517 | Brain : a journal of neurology |
| 2025 | Medium | SCARA5 enhances intracellular availability of bioactive ferrous iron (Fe2+) by promoting autophagic degradation of ferritin (the major iron storage protein), thereby sensitizing HCC cells to ferroptosis induced by erastin and RSL3. SCARA5-deficient cells showed reduced ferroptosis sensitivity and contributed to sorafenib resistance. | PMID:39954713 | Cellular signalling |
| 2025 | Medium | SCARA5 physically interacts with GPX4 (glutathione peroxidase 4), negatively regulating its expression. Baicalein promotes SCARA5 expression (via inhibiting DNMT1-mediated methylation of the SCARA5 promoter), which through its negative effect on GPX4 promotes ferroptosis in hepatic stellate cells. HSC-specific knock-in of SCARA5 alleviated liver fibrosis in mice. | PMID:41270385 | Phytomedicine |
| 2025 | Low | SCARA5 physically interacts with FTL (ferritin light chain) protein, and SCARA5 upregulation reduces FTL protein ubiquitination, thereby stabilizing FTL and promoting ferroptosis by inhibiting mitochondrial damage in colon cancer cells. | PMID:40084377 | American journal of cancer research |
| 2025 | Low | FOXO1 transcription factor positively regulates SCARA5 expression in human endometrial stromal cells. Knockdown of FOXO1 decreased SCARA5 expression, and FOXO1 protein was identified as a direct target of miR-424 (via its 3'-UTR by luciferase assay). miR-424/miR-503 overexpression suppressed SCARA5 expression during decidualization. | PMID:40085209 | Medical molecular morphology |

## Citations

- PMID:16407294
- PMID:19154717
- PMID:20038795
- PMID:24061576
- PMID:25259650
- PMID:27035566
- PMID:27647835
- PMID:27793664
- PMID:29093466
- PMID:29189991
- PMID:30249289
- PMID:31126000
- PMID:34150631
- PMID:36513999
- PMID:38123517
- PMID:39954713
- PMID:40084377
- PMID:40085209
- PMID:41270385
