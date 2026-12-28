---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/SHOX2
affinage_run_date: 2026-06-10T07:46:31
uniprot_accession: O60902
self_evaluation_pairwise: win
n_discoveries: 30
citation_count: 30
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for SHOX2 (human)

## Current model (mechanistic narrative)

SHOX2 is a paired-related homeodomain transcription factor that governs tissue-specific cell fate decisions across cardiac pacemaker, skeletal, palatal, sensory, and metabolic lineages by acting as a context-dependent transcriptional repressor and activator [PMID:9482898, PMID:17481601]. In the developing heart, SHOX2 is required for sinoatrial node (SAN) recruitment and differentiation, where it directly represses the Nkx2.5 promoter and sits within a Tbx5–Shox2–Bmp4 cascade: it binds and activates the Bmp4 promoter, and BMP4–Smad signaling (with pSmad1/5/8 occupying the Hcn4 regulatory region) drives the pacemaker gene program including Hcn4, Tbx3, and Cx45 while suppressing working-myocardial genes [PMID:17372176, PMID:19166829, PMID:20858598, PMID:25488669, PMID:23767866]. SHOX2 physically co-occupies the genome with Nkx2-5 and Tbx5 and antagonizes Nkx2-5 transcriptional output to specify pacemaker identity [PMID:26138475]. Its repressor activity on Nkx2.5 requires ERK1/2-mediated phosphorylation at Ser92 and Ser110, which enables promoter binding, and SHOX2 interacts with the PP2A B56δ subunit [PMID:24847033]. In the proximal limb (stylopod), SHOX2 controls chondrocyte proliferation and maturation and osteogenesis by restraining BMP activity and regulating Runx2/Ihh, acting at cis-regulatory enhancers co-occupied with Pbx/Meis Hox-TALE factors [PMID:17481601, PMID:23038774, PMID:27287812]. SHOX2 is additionally required for anterior palate and palatine-process osteogenesis through lineage-specific enhancer control, for temporomandibular joint development, and for specification of discriminative-touch low-threshold mechanoreceptors via TrkB expression downstream of Runx3 suppression [PMID:16141225, PMID:31649032, PMID:18514492, PMID:22103411]. In adipocytes it directly binds C/EBPα to repress Adrb3 and limit lipolysis [PMID:23798383]. In cancer, SHOX2 drives EMT and metastasis by upregulating TGF-β receptor I and by forming a SHOX2–STAT3 complex that activates WASF3 transcription [PMID:24746361, PMID:34465361]. Human SHOX2 mutations cause familial atrial fibrillation and sinus node dysfunction through loss of transactivation activity, and human SHOX can functionally replace mouse Shox2 in SAN formation [PMID:30443179, PMID:31354791, PMID:21454626].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding
- **localization:** GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-74160 Gene expression (Transcription), R-HSA-1266738 Developmental Biology, R-HSA-162582 Signal Transduction, R-HSA-1643685 Disease
- **partners:** NKX2-5, TBX5, C/EBPALPHA, STAT3, SOX5, SOX6, PBX, PPP2R5D
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | Medium | SHOX2 (originally named SHOT/OG12X) encodes a paired-related homeodomain transcription factor with two isoforms (SHOTa and SHOTb) sharing identical homeodomains and a C-terminal 14-amino-acid motif characteristic of craniofacially expressed homeodomain proteins; its mouse ortholog OG-12 is expressed in sinus venosus, diencephalon, nasal capsule, palate, eyelid, and limbs during embryogenesis. | PMID:9482898 | Proceedings of the National Academy of Sciences of the United States of America |
| 2005 | High | Shox2 is required intrinsically in the anterior secondary palate mesenchyme for palatogenesis; Shox2-/- mice develop an anterior-restricted incomplete cleft palate due to altered cell proliferation and apoptosis, ectopic Fgf10 and Fgfr2c expression, and failure of midline contact and fusion. Tissue recombination experiments showed that signals from the anterior palatal epithelium drive mesenchymal Shox2 expression, and BMP activity is necessary but not sufficient for its induction. | PMID:16141225 | Development (Cambridge, England) |
| 2007 | High | Shox2 is required for the development of sinus venosus myocardium including the sinoatrial nodal region; Shox2-/- mice show severe hypoplasia of the SAN and aberrant expression of connexin 40, connexin 43, and Nkx2.5 specifically within the sinoatrial nodal region, establishing Shox2 as a critical regulator of SAN recruitment. | PMID:17372176 | Circulation |
| 2007 | High | Shox2 is required for chondrocyte proliferation and maturation in the proximal limb (stylopod); Shox2 deficiency causes virtual elimination of the stylopod due to failed chondrogenesis and endochondral ossification, with downregulation of Runx2, Runx3, and Ihh. Ectopic Bmp4 expression in the proximal limb of Shox2 mutants underlies the downregulation of Runx2. Shox2 can act as both a transcriptional activator and repressor in different cell types. | PMID:17481601 | Developmental biology |
| 2008 | High | Conditional inactivation of Shox2 in cranial neural crest-derived cells causes TMJ dysplasia including condyle and glenoid fossa abnormalities and ankylosis (disc fusion), associated with reduced cell proliferation and altered osteogenic gene expression. | PMID:18514492 | Mechanisms of development |
| 2009 | High | Shox2 is essential for sinoatrial node differentiation by directly repressing Nkx2.5 promoter activity; Shox2-null mice show loss of Tbx3 and Hcn4 expression and ectopic activation of Nkx2.5, Nppa, and Cx40 in the SAN region. Shox2 overexpression in Xenopus embryos extensively represses Nkx2.5 in the developing heart. | PMID:19166829 | Developmental biology |
| 2010 | High | Shox2 directly activates the Bmp4 gene by binding the Bmp4 promoter (shown by ChIP assay) and activating transcription in luciferase reporter assays; Tbx5 acts upstream of Shox2 in the inflow tract, and Tbx5 cooperates with Nkx2.5 to regulate Shox2 and Bmp4 expression. This establishes a Tbx5–Shox2–Bmp4 transcriptional cascade in the pacemaker region. | PMID:20858598 | Human molecular genetics |
| 2010 | Medium | Shox2 is required for normal skeletal, neural and muscular development in the proximal forelimb; Shox2 mutants show an innervation deficiency of the dorsal forelimb including complete absence of the radial and axillary nerves, and triceps muscle abnormalities, demonstrating that Shox2 coordinates multiple tissue types in the proximal limb. | PMID:21156168 | Developmental biology |
| 2011 | High | Human SHOX and mouse Shox2 are functionally redundant for SAN formation and pacemaking: both possess similar transcriptional repressive activity on the Nkx2.5 promoter in cell cultures. Knock-in of human SHOX in place of mouse Shox2 rescues SAN development and pacemaking function, demonstrating direct functional interchangeability. | PMID:21454626 | The Journal of biological chemistry |
| 2011 | High | Shox2 is required for the specification of category I low-threshold mechanoreceptive (discriminative touch) neurons in glabrous skin, including Merkel cell and Meissner corpuscle innervation. Shox2 is expressed early in all sensory neurons and later becomes restricted to Ret/TrkB-expressing touch-sensitive neurons. Conditional Shox2 deletion abrogates TrkB expression; Runx3 suppresses Shox2, and Shox2 is necessary for TrkB expression, establishing these interactions as required for diversification of TrkB+ and TrkC+ mechanoreceptive neurons. | PMID:22103411 | The European journal of neuroscience |
| 2012 | High | Shox2 regulates progression through chondrogenesis at two distinct stages: (1) onset of early differentiation and (2) transition to maturation and hypertrophy. Shox2 deletion in chondrocytes causes precocious maturation/hypertrophy driven by elevated BMP activity (Bmp2 and Bmp4), and shRNA-mediated Shox2 knockdown in mesenchymal stem cells results in spontaneous early chondrogenesis without BMP supplementation. | PMID:23038774 | Journal of cell science |
| 2013 | High | Shox2 is a molecular determinant of depot-specific adipocyte function; fat-specific Shox2 disruption causes loss of subcutaneous fat and a twofold increase in β3-adrenergic receptor (Adrb3) expression and lipolytic rate. Shox2 directly interacts with C/EBPα and attenuates its transcriptional activity on the Adrb3 promoter, thereby repressing Adrb3 and reducing lipolysis. | PMID:23798383 | Proceedings of the National Academy of Sciences of the United States of America |
| 2013 | High | Shox2 ablation in embryoid bodies (EBs) substantially slows spontaneous contraction rates and alters the pacemaker gene program: downregulation of HCN4, Cx45, Tbx2, Tbx3, and BMP4, and upregulation of Cx40, Cx43, Nkx2.5, and Tbx5. This phenotype is rescued by exogenous BMP4, confirming Shox2 operates through BMP4 to regulate the pacemaker program. | PMID:23767866 | Stem cells and development |
| 2014 | High | Shox2 regulates dorsal mesenchymal protrusion (DMP) development via the BMP–Smad signaling pathway: Shox2(-/-) mice have hypoplastic DMP with reduced Bmp4 and Hcn4 expression. Conditional Bmp4 deletion or BMP inhibition (Noggin overexpression) via Shox2-Cre recapitulates DMP hypoplasia. pSmad1/5/8 directly binds the Hcn4 regulatory region, confirming that Shox2 drives Hcn4 expression through BMP–Smad signaling. | PMID:25488669 | The Journal of biological chemistry |
| 2014 | High | Phosphorylation of Shox2a at Ser92 and Ser110 by ERK1/2 is required for its function as a transcriptional repressor of Nkx2.5; the B56δ regulatory subunit of PP2A interacts with Shox2a (yeast two-hybrid and co-IP). Non-phosphorylatable Shox2a-S92AS110A mutant shows compromised repression of the Nkx2.5 promoter and fails to rescue SAN defects in Shox2 mutant mice, though it retains nuclear localization and dimerization. Phosphorylation is required for Shox2a to bind consensus sequences in the Nkx2.5 promoter. | PMID:24847033 | Journal of the American Heart Association |
| 2014 | Medium | SHOX2 directly activates NPPB transcription and activates ACAN via cooperation with SOX5/SOX6 and SOX9 (the SOX trio). SHOX2 dimerizes with itself and physically interacts with SOX5/SOX6, demonstrated by yeast two-hybrid and co-immunoprecipitation assays. | PMID:24421874 | PloS one |
| 2014 | High | Shox2 interacts with Nkx2-5 directly (shown by co-occupancy studies) and genome-wide ChIP-seq reveals substantial co-occupancy of Shox2, Nkx2-5, and Tbx5. Shox2 antagonizes the transcriptional output of Nkx2-5 in pulmonary vein (PV) myocardium and in a functional Nkx2-5+ domain within the SAN, determining pacemaker cell fate. | PMID:26138475 | Development (Cambridge, England) |
| 2014 | Medium | Tbx4 binds to T-box binding sites within the Shox2/SHOX2 promoter (demonstrated by EMSA) and activates Shox2 expression in fore- and hindlimbs. Shox2 in turn inhibits Tbx4 expression specifically in forelimbs, suggesting a feedback regulatory loop between Tbx4 and Shox2 in limb development. | PMID:24347445 | Developmental dynamics |
| 2014 | Medium | SHOX2 is a direct target of miR-375 in breast cancer cells; miR-375-mediated suppression of EMT is reversed by forced SHOX2 expression. SHOX2 acts as a transcription factor to upregulate TGF-β receptor I (TβR-I) expression, and TβR-I inhibition abolishes EMT elicited by ectopic SHOX2, establishing the SHOX2–TGF-β signaling axis as essential for SHOX2-induced EMT. | PMID:24746361 | Neoplasia (New York, N.Y.) |
| 2014 | Medium | Mice lacking Shox2 in the brain (Nestin-Cre) show impaired cerebellar development: loss of Shox2 in Purkinje cells reduces Shh expression, causing precocious differentiation and migration of granule cell precursors (GCPs) from the EGL. This correlates with premature Bmp4 expression in dorsal cerebellar granule cells, suggesting Shox2 maintains the Shh/Bmp balance in the dorsal cerebellum. | PMID:25528224 | Developmental biology |
| 2015 | Medium | Shox2 is required in the brain for the development of the facial motor nucleus; Shox2 elimination (Nestin-Cre) causes elevated cell death in the facial motor nucleus, impaired axonal projection of visceral motor neurons, and loss of dorsomedial and ventromedial subnuclei. Changes in Isl1, Phox2b, Shh, and Ptch1 expression indicate Shox2 regulates vMN fate factors and Hedgehog signaling in this context. | PMID:26156498 | BMC neuroscience |
| 2016 | Medium | SHOX2 missense mutation p.H283Q severely affects SHOX2 pacemaker function in transactivation studies and zebrafish phenotypic rescue experiments. A 3'UTR variant (c.*28T>C) creates a functional binding site for hsa-miR-92b-5p, leading to reduced SHOX2 expression, and patients carrying this variant have significantly longer PR intervals. SHOX2 expression is significantly reduced in right atrial appendages of AF patients compared to sinus rhythm patients. | PMID:27138930 | Basic research in cardiology |
| 2016 | High | ChIP-seq reveals that Shox2 functions as a repressor in the osteogenic lineage via interaction with cis-regulatory enhancers clustering around skeletogenic genes also bound by Hox-TALE factors. Pbx ChIP-seq identifies genome-wide co-occupancy of Pbx, Meis, and Shox2 at proximal limb enhancers; osteogenic lineage-specific Shox2 inactivation recapitulates the stylopod loss phenotype. | PMID:27287812 | Development (Cambridge, England) |
| 2018 | Medium | SHOX2 loss-of-function mutation p.R194X (nonsense) results in a mutant protein with no transcriptional activity compared to wild-type, demonstrated by dual-luciferase reporter assay, and co-segregates with familial AF with complete penetrance. | PMID:30443179 | International journal of medical sciences |
| 2019 | Medium | SHOX2 rare variants p.P33R and p.G77D associated with sinus node dysfunction and AF show significantly impaired transactivation activity in reporter assays. p.G77D and p.H283Q exhibit dominant-negative effects with reduced heart rates in zebrafish and cause pericardial edema. p.P33R mutant reduces Bmp4 target gene expression in zebrafish hearts, linking SHOX2 missense variants to reduced BMP4 downstream signaling. | PMID:31354791 | Frontiers in genetics |
| 2019 | High | Shox2 controls osteogenesis of the palatine process of the maxilla by binding distal cis-regulatory elements in an anterior palate-specific manner; H3K27ac ChIP-seq and transposase-accessible chromatin (ATAC-seq) analyses show Shox2 controls skeletogenic and pattern specification genes associated with accessible chromatin in the anterior palate. The palatine process of the maxilla and the palatine arise from distinct cell lineages. | PMID:31649032 | The Journal of biological chemistry |
| 2020 | Medium | TNF-α suppresses SHOX2 expression in nucleus pulposus cells through the NF-κB signaling pathway (not through MAPK), as demonstrated by viral transfection and Western blot analysis, and this suppression is associated with intervertebral disc degeneration progression in rats. | PMID:32816304 | Journal of orthopaedic research |
| 2021 | High | SHOX2 directly activates WASF3 transcription and recruits activated STAT3 to the WASF3 promoter, where SHOX2 and STAT3 form a functional immunocomplex to promote WASF3 transcriptional activity in breast cancer cells, driving metastasis. WASF3 knockdown abrogates SHOX2-induced metastasis but not SHOX2-dependent tumorigenesis. | PMID:34465361 | Journal of experimental & clinical cancer research |
| 2023 | Low | SHOX2 promotes prostate cancer proliferation and metastasis through activation of NPHP4 transcription, which interferes with the Hippo-YAP signaling pathway; SHOX2 absence inhibits PCa growth and invasion, and SHOX2 overexpression promotes these effects, with NPHP4 identified as a downstream transcriptional target of SHOX2. | PMID:37664594 | iScience |
| 2024 | Medium | IGF2BP2 is required for m6A modification of Shox2 mRNA in hippocampal neurons; overexpression of IGF2BP2 in the hippocampus increases Shox2 expression and protects against microgravity-induced neuronal senescence and learning/memory decline. Increased Shox2 expression reduces senescence-associated secretory phenotype factors and improves synapse-related gene expression. | PMID:38812544 | iScience |

## Citations

- PMID:16141225
- PMID:17372176
- PMID:17481601
- PMID:18514492
- PMID:19166829
- PMID:20858598
- PMID:21156168
- PMID:21454626
- PMID:22103411
- PMID:23038774
- PMID:23767866
- PMID:23798383
- PMID:24347445
- PMID:24421874
- PMID:24746361
- PMID:24847033
- PMID:25488669
- PMID:25528224
- PMID:26138475
- PMID:26156498
- PMID:27138930
- PMID:27287812
- PMID:30443179
- PMID:31354791
- PMID:31649032
- PMID:32816304
- PMID:34465361
- PMID:37664594
- PMID:38812544
- PMID:9482898
