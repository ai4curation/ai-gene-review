---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CREB5
affinage_run_date: 2026-06-09T22:57:19
uniprot_accession: Q02930
self_evaluation_pairwise: tie
faith_pct: 100.0
n_discoveries: 28
citation_count: 28
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CREB5 (human)

## Current model (mechanistic narrative)

CREB5 is a bZIP/ATF-family transcription factor that binds cAMP response elements (CRE) as a homodimer or as a heterodimer with c-Jun or CRE-BP1, and functions as a CRE-dependent transcriptional activator whose weak intrinsic activity is enhanced by TPA/PKC signaling [PMID:8378084]. It acts largely as a context-dependent transcriptional hub, directly occupying promoters and enhancers of diverse targets and reprogramming oncogenic and developmental gene programs. In prostate cancer, CREB5 physically interacts with the androgen receptor (AR) and the pioneer factor FOXA1 together with cofactors GRHL2, HOXB13, TBX3 and NFIC, redirecting AR transcriptional output at MYC and cell-cycle genes to drive enzalutamide resistance [PMID:31747605, PMID:35550030], and it cooperates with AP-1 proteins to control basal/stem-like programs including FOSL1 [PMID:41954995]. Across other malignancies it directly transactivates target genes by binding their promoters: MET in colorectal and liver cancer [PMID:32843066], TOP1MT in cisplatin-resistant HNSCC under AKT-driven nuclear translocation [PMID:35773668], OLIG2 in glioma stem cells [PMID:38418476], TNC in liver cancer EMT [PMID:39915455], APLN to drive lymphangiogenesis in cervical cancer [PMID:41145436], and ID1 in DIPG where it collaborates with the SWI/SNF subunit BRG1 [PMID:40246858]. In development, Creb5 marks superficial-zone articular chondrocytes and is required for TGF-β/EGFR-induced Prg4 (lubricin) expression and for synovial joint and articular cartilage formation, where it autoregulates its own promoters and binds Gdf5 and Sfrp2 regulatory elements [PMID:33712729, PMID:36435829, PMID:40472036]; it likewise cooperates with TGF-β in perimysial fibroblasts to activate Fgf18 during pharyngeal muscle development [PMID:36542062]. CREB5 activity and abundance are tightly regulated: AKT signaling promotes its nuclear translocation [PMID:35773668], SPOP catalyzes non-degradative K63-polyubiquitination at K432 to restrain its activation of MET [PMID:37996058], and its expression is governed by microRNAs and chromatin-level inputs including super-enhancers and oncohistone-remodeled H3K27me3 landscapes [PMID:35662106, PMID:39915455, PMID:40246858]. CREB5 also suppresses ferroptosis through NR4A1/PGC-1α/GPX4 and ApoL6 lipid-handling axes [PMID:41856459, PMID:41700484] and drives immune-checkpoint resistance by inducing extracellular-matrix collagen deposition that engages inhibitory collagen-LAIR1 signaling [PMID:bio_10.1101_2025.04.22.649109].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus, GO:0005654 nucleoplasm
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1643685 Disease, R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death, R-HSA-168256 Immune System
- **partners:** AR, FOXA1, JUN, ATF2, BRG1, SPOP, GRHL2, HOXB13
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1993 | Medium | CREB5 (CRE-BPa) binds to CRE (cAMP response element) as a homodimer or heterodimer with c-Jun or CRE-BP1, and functions as a CRE-dependent transcriptional activator. Its weak trans-activating capacity is enhanced 2.7- to 3.6-fold by TPA treatment, conferring TPA inducibility on CRE-dependent transcription. Three alternative splicing forms (alpha, beta, gamma, delta) were identified. | PMID:8378084 | Oncogene |
| 2019 | High | CREB5 confers enzalutamide (androgen receptor antagonist) resistance in prostate cancer cells. In AR-expressing prostate cancer cells, CREB5 enhances AR transcriptional activity at a subset of promoters and enhancers upon enzalutamide treatment, including MYC and cell cycle genes. | PMID:31747605 | Cell reports |
| 2020 | High | CREB5 directly interacts with the MET promoter and transcriptionally activates the HGF-MET signaling pathway, promoting invasiveness and metastasis of colorectal cancer cells. Inhibition of MET reduced invasion and metastasis of CREB5-overexpressing CRC cells. | PMID:32843066 | Journal of experimental & clinical cancer research : CR |
| 2021 | High | Creb5 is specifically expressed in superficial zone articular chondrocytes and is required for TGF-β and EGFR signaling to induce Prg4 (lubricin) expression. Creb5 directly binds to two Prg4 promoter-proximal regulatory elements that display open chromatin conformation specifically in superficial zone chondrocytes. Forced expression of Creb5 in deep zone chondrocytes confers competence for TGF-β/EGFR-induced Prg4 expression. | PMID:33712729 | Communications biology |
| 2022 | High | CREB5 physically interacts with AR (androgen receptor), the pioneer factor FOXA1, and other co-factors (GRHL2, HOXB13, TBX3, NFIC) at transcription regulatory elements active in mCRPC. CREB5 overexpression causes extensive reprogramming of nuclear protein-protein interactions in response to enzalutamide. CREB5/FOXA1 co-interaction is associated with Wnt signaling and EMT pathways. | PMID:35550030 | eLife |
| 2022 | High | Creb5 is necessary to initiate expression of signaling molecules directing synovial joint formation and articular cartilage development from perichondrial precursors. Postnatal deletion of Creb5 in articular cartilage leads to loss of flat superficial zone articular chondrocytes, loss of Prg4 and Wif1 expression, and non-cell-autonomous upregulation of Ctgf. Creb5 promotes joint formation partly by inducing signaling molecules that block a Wnt5a autoregulatory loop. | PMID:36435829 | Nature communications |
| 2022 | Medium | Creb5 cooperates with TGF-β signaling in perimysial fibroblasts to activate Fgf18 expression, which in turn supports pharyngeal (levator veli palatini) muscle development. Loss of TGF-β signaling leads to defects in perimysial fibroblasts and muscle malformation in the soft palate. | PMID:36542062 | eLife |
| 2022 | Medium | CREB5 transcriptionally activates TOP1MT expression via a canonical CRE motif. AKT signaling induced by cisplatin promotes nuclear translocation of CREB5 in cisplatin-resistant HNSCC cells. CREB5 silencing triggers mitochondrial apoptosis, and TOP1MT overexpression reverses this effect. | PMID:35773668 | BMC medicine |
| 2022 | Medium | Silencing CREB5 impaired hypoxia-induced vasculogenic mimicry (formation of 3D channel-like structures) in MDA-MB-231 breast cancer cells. miR-204 directly binds to the 3'-UTR of CREB5 and negatively regulates CREB5 expression in breast cancer cells. | PMID:35662106 | Cancer biomarkers |
| 2023 | High | SPOP (speckle-type POZ protein) facilitates non-degradative K63-polyubiquitination of CREB5 at the K432 site, hindering CREB5's ability to activate the receptor tyrosine kinase MET. A liver cancer-associated SPOP mutant S119N disrupts SPOP-CREB5 interaction and impairs CREB5 ubiquitination, leading to MET pathway activation. | PMID:37996058 | Biochimica et biophysica acta. Molecular cell research |
| 2023 | Medium | CREB5 cooperates with ATF2 in colorectal cancer: ATF2 negatively regulates transcription of miR-3913-5p by binding to its promoter, and miR-3913-5p directly targets the 3'-UTR of CREB5. CREB5 is required for ATF2 to regulate miR-3913-5p levels, establishing a regulatory feedback axis. | PMID:37816820 | Communications biology |
| 2024 | Medium | Semaglutide regulates myocardial energy metabolism through the Creb5/NR4a1 axis in the PI3K/AKT pathway, reducing NR4a1 expression and its translocation to mitochondria. NR4a1 knockdown ameliorates mitochondrial dysfunction and abnormal glucose and lipid metabolism in the heart. | PMID:38834564 | Nature communications |
| 2024 | Medium | CREB5 promotes proliferation and self-renewal of glioma stem cells (GSCs). CREB5 shRNA knockdown prevents GSC proliferation and self-renewal in vitro and decreases tumor-forming ability in vivo. CREB5 directly regulates OLIG2 expression, as demonstrated by luciferase reporter assay and ChIP assay. | PMID:38418476 | Cell death discovery |
| 2024 | Medium | CREB5 expression is directly regulated by ZNF384-fusion (Z-fusion) proteins in B-ALL. Z-fusion proteins bind to regulatory regions of CREB5, as confirmed by ChIP-qPCR, establishing CREB5 as a direct transcriptional target. | PMID:39015025 | Cancer medicine |
| 2025 | High | Creb5 directly binds to its own two promoters (autoregulation) and to the regulatory regions of Gdf5 and Sfrp2 in joint progenitors. Creb5 binding sites in Creb5 promoters, Gdf5, and Sfrp2 regulatory elements are necessary for transgene expression in developing synovial joints. Creb5 activates Barx1 specifically in the outer joint interzone, while activating Gdf5 and Sfrp2 in the inner joint interzone. | PMID:40472036 | Proceedings of the National Academy of Sciences of the United States of America |
| 2025 | High | CREB5 drives immune checkpoint blockade resistance in melanoma by promoting a mesenchymal-like phenotype and upregulating extracellular matrix genes including collagens and collagen-stabilizing factors. Tumor-intrinsic collagen deposition mediates resistance through collagen-LAIR1 inhibitory signaling on immune cells. Deletion of LAIR1 or overexpression of decoy receptor LAIR2 in tumors abrogated CREB5-induced resistance. | PMID:bio_10.1101_2025.04.22.649109 | bioRxiv |
| 2025 | Medium | CREB5 promotes synovial lining fibroblast quiescence through HB-EGF-EGFR signaling, which leads to phosphorylation of CREB5. Perturbation of the EGFR-CREB5 axis abolishes fibroblast proximity-sensing and blocks synovial lining fibroblast differentiation. Pharmacologic activation of CREB5 or EGFR ligand HB-EGF is sufficient to induce synovial lining fibroblast differentiation. | PMID:41427340 | bioRxiv |
| 2025 | Medium | CREB5 transcriptionally activates tenascin-C (TNC) by directly binding to its promoter region, promoting EMT in liver cancer cells. ERS (endoplasmic reticulum stress) activation enhances CREB5 expression via super-enhancer-mediated regulation. | PMID:39915455 | Cell death & disease |
| 2025 | Medium | CREB5 transcriptionally activates APLN (apelin) by directly binding to its canonical TGACG motif in the promoter region, promoting APLN-mediated lymphangiogenesis and lymph node metastasis in cervical cancer. | PMID:41145436 | Cell death discovery |
| 2025 | Medium | CREB5 promotes neural stem/progenitor cell (NSPC) proliferation by binding to the AP-1 site in the NFIX promoter, enhancing NFIX expression. CREB5 knockdown reduced cell viability, neurosphere formation, and BrdU/Ki-67-positive cells; overexpression had opposing effects. NFIX alteration reversed the proliferative effects of CREB5. | PMID:40862718 | Cells |
| 2025 | Medium | H3.3K27M oncohistone directly enhances CREB5 expression by reshaping the H3K27me3 landscape at the CREB5 locus, particularly at super-enhancer regions. CREB5 mediates elevated ID1 levels in H3.3K27M/ACVR1WT DIPG, promoting tumor growth. CREB5 collaborates with BRG1, the SWI/SNF chromatin remodeling complex catalytic subunit, to drive oncogenic transcriptional changes. | PMID:40246858 | Nature communications |
| 2025 | Medium | CREB5 interacts with AP-1 proteins and binds to regulatory elements of AP-1 target genes in prostate cancer, regulating basal and stem cell-like transcriptional programs including FOSL1. CREB5 overexpression in AR-positive cells promoted colony growth with tumorigenic properties and increased tumor size in vivo. | PMID:41954995 | Oncotarget |
| 2026 | Medium | CREB5 directly activates NR4A1 transcription and thereby promotes NR4A1-dependent transcription of PGC-1α, inhibiting ferroptosis in nucleus pulposus cells by restoring anti-ferroptotic enzyme GPX4 and suppressing ACSL4. In vivo, CREB5 delivery preserved disc height and reduced lipid peroxidation in a rat IDD model. | PMID:41856459 | Osteoarthritis and cartilage |
| 2026 | Medium | CREB5 inhibits neuronal ferroptosis after spinal cord injury by enhancing transcription of ApoL6 (a lipolysis-related protein), which inhibits decomposition of neuronal lipid droplets, reducing free fatty acid release and fatty acid oxidation, thereby decreasing ROS and lipid peroxidation. | PMID:41700484 | CNS neuroscience & therapeutics |
| 2016 | Medium | CREB5 is a direct target gene of miR-590-5p, as confirmed by dual-luciferase assay and western blot. Knockdown of CREB5 in human monocytes increased TNF-α levels and enhanced expression of phospho-NF-κB p65 and NF-κB p65, placing CREB5 upstream of NF-κB signaling in opioid-induced immunosuppression. | PMID:26978739 | Translational psychiatry |
| 2024 | Low | CREB5 is transcriptionally activated by FOXQ1, which binds to the CREB5 promoter. CREB5 mediates the protective role of FOXQ1 in sepsis-induced acute kidney injury by modulating the NF-κB signaling axis; CREB5 overexpression suppressed phosphorylation and nuclear transport of p65. | PMID:38960057 | Biochimica et biophysica acta. Molecular basis of disease |
| 2027 | Low | miR-32533 targets CREB5, which interacts with the ADAM10, BACE1, and PS1 promoters, enhancing Aβ production through BACE1 and PS1 upregulation while suppressing non-amyloidogenic APP processing via ADAM10 downregulation in Alzheimer's disease models. | PMID:39840513 | Advanced science |
| 2026 | Low | Reduced ECM stiffness in TMJOA deactivates the PI3K-AKT pathway, reducing nuclear translocation of CREB5, which in turn limits PLPP3 expression. CREB5 transcriptionally regulates PLPP3 in superficial zone chondrocytes. | PMID:41870835 | Molecular biomedicine |

## Citations

- PMID:26978739
- PMID:31747605
- PMID:32843066
- PMID:33712729
- PMID:35550030
- PMID:35662106
- PMID:35773668
- PMID:36435829
- PMID:36542062
- PMID:37816820
- PMID:37996058
- PMID:38418476
- PMID:38834564
- PMID:38960057
- PMID:39015025
- PMID:39840513
- PMID:39915455
- PMID:40246858
- PMID:40472036
- PMID:40862718
- PMID:41145436
- PMID:41427340
- PMID:41700484
- PMID:41856459
- PMID:41870835
- PMID:41954995
- PMID:8378084
- PMID:bio_10.1101_2025.04.22.649109
