---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/MMP10
affinage_run_date: 2026-06-10T02:59:50
uniprot_accession: P09238
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 38
citation_count: 36
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for MMP10 (human)

## Current model (mechanistic narrative)

MMP-10 (stromelysin-2) is a secreted, autocatalytically activatable zinc-dependent metalloproteinase that remodels the extracellular matrix and orchestrates downstream protease cascades during tissue repair, inflammation, and angiogenesis [PMID:15870107, PMID:9427548]. As a proteolytic hub it both activates other matrix proteases—processing pro-MMP-1 to drive collagenolysis and capillary tube regression in endothelial cells [PMID:15870107] and processing proMMP-9 in macrophages to enable cartilage resorption during endochondral ossification [PMID:34173256]—and directly cleaves matrix and signaling substrates including laminin-5 in keratinocytes (controlling migration through β1-integrin/FAK signaling) [PMID:15371548] and nephrin in podocytes [PMID:40328459]. Its catalytic domain is inhibited by TIMP-1 and TIMP-2, with the MMP-10·TIMP-1 interface defined crystallographically [PMID:22427646, PMID:35101440]. A central biological role is in myeloid cells, where MMP-10 promotes macrophage migration and invasion over fibronectin [PMID:23691065], moderates inflammatory (M1) activation and favors M2 polarization via STAT3 [PMID:27316687, PMID:37844469], controls collagenolytic activity through MMP-8/MMP-13 expression [PMID:25927164], mediates TLR7 immune tolerance [PMID:30564235], and is required for efficient repair after lung infection, colitis, hindlimb ischemia, muscle injury, and bone fracture [PMID:27316687, PMID:23044923, PMID:24123596, PMID:25414484, PMID:34173256]. MMP-10 transcription is integrated by numerous inputs, being induced by TGF-β/MEF2A [PMID:19935709], VEGF/Ets-1 [PMID:20432469], and SOX9/Wnt-β-catenin [PMID:38993791] and repressed by ZNF267, CHF1/Hey2, Ski-mediated H3K9 trimethylation, and the TRIM35/RelB non-canonical NF-κB axis [PMID:16054593, PMID:22079635, PMID:32198114, PMID:39865905]. A missense variant (p.L245P) identified in families with premature myocardial infarction alters the MMP-10–TIMP-1 interface and renders macrophages less migratory and more pro-inflammatory, linking MMP-10 to cardiovascular disease [PMID:38806571].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016787 hydrolase activity, GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity
- **localization:** GO:0005576 extracellular region, GO:0031012 extracellular matrix
- **pathway (Reactome):** R-HSA-1474244 Extracellular matrix organization, R-HSA-168256 Immune System, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** TIMP1, TIMP2, MMP1, MMP9
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | High | MMP-10 activates pro-MMP-1, and both MMP-10 and MMP-1 are required for capillary tube regression in 3D collagen matrices; serine proteases (plasma kallikrein, trypsin, neutrophil elastase, cathepsin G, tryptase, chymase) activate pro-MMP-10, which in turn activates MMP-1 to drive collagen proteolysis, tube collapse, and endothelial cell apoptosis. siRNA silencing of MMP-10 markedly delayed regression, while adenoviral overexpression of MMP-10 accelerated it. | PMID:15870107 | Journal of cell science |
| 2004 | High | Active stromelysin-2 (MMP-10) degrades laminin-5 in vitro, and constitutively active MMP-10 expressed in keratinocytes in vivo disrupts laminin-5 deposition, mislocalizes β1-integrins and phosphorylated focal adhesion kinase at the wound edge, and increases keratinocyte apoptosis, indicating MMP-10 controls keratinocyte migration through regulated matrix degradation. | PMID:15371548 | Molecular biology of the cell |
| 2012 | High | Crystal structure of TIMP-1 bound to the MMP-10 catalytic domain solved at 1.9 Å; TIMP-1 inhibits MMP-10cd with Ki = 1.1 × 10⁻⁹ M and TIMP-2 with Ki = 5.8 × 10⁻⁹ M, both ~10-fold weaker than their inhibition of the closely related MMP-3. Structural comparison with MMP-3·TIMP-1 revealed interface differences explaining the differential binding. | PMID:22427646 | The Journal of biological chemistry |
| 2013 | High | MMP10 is required for macrophage migration and invasion; RNAi silencing of MMP10 in primary macrophages markedly reduced migration (reversed by exogenous active MMP10 protein), and Mmp10⁻/⁻ bone marrow-derived macrophages showed significantly reduced migration over fibronectin and impaired invasion into Matrigel supplemented with fibronectin. | PMID:23691065 | PloS one |
| 2016 | High | MMP10 moderates macrophage inflammatory activation: Mmp10⁻/⁻ mice showed ~3-fold more macrophages in infected lungs, elevated M1 markers and reduced M2 markers; global gene expression showed infection-induced transcriptional changes persisted in Mmp10⁻/⁻ macrophages. Adoptive transfer of wild-type BMDMs normalized morbidity in Mmp10⁻/⁻ recipients, demonstrating the protective effect is macrophage-derived MMP10. | PMID:27316687 | Journal of immunology |
| 2015 | High | MMP-10 from alternatively activated (M2) resident macrophages regulates collagenolytic activity in wounds by controlling expression of metallocollagenases MMP-8 and MMP-13 (particularly MMP-13); Mmp10⁻/⁻ wounds showed increased collagen deposition, skin stiffness, and reduced collagenolytic activity. Ablation and adoptive transfer experiments confirmed the effect is macrophage-derived. | PMID:25927164 | The Journal of investigative dermatology |
| 2012 | High | Loss of MMP10 exacerbates DSS-induced colitis and impairs resolution of inflammation; MMP10 is produced predominantly by infiltrating myeloid cells in murine and human colitis, and bone marrow transplant experiments confirmed that bone marrow-derived MMP10 contributes to disease severity. Mmp10⁻/⁻ mice had higher propensity for dysplasia after repeated DSS exposure. | PMID:23044923 | Laboratory investigation |
| 2009 | High | TGF-β transcriptionally induces MMP-10 in mammary epithelial cells through MEF2A: TGF-β promotes proteasome-dependent degradation of class IIa HDACs, leading to increased acetylation of MEF2A and core histones around the MEF2 site of the MMP-10 promoter, driving transactivation. Knockdown of MEF2A reduced MMP-10 induction; knockdown of class IIa HDACs increased it. | PMID:19935709 | Oncogene |
| 2005 | Medium | Zinc finger protein ZNF267 is a negative transcriptional repressor of MMP-10: ZNF267 is constitutively nuclear, its KRAB-A domain mediates repressor activity, it binds the MMP-10 promoter region (demonstrated by ChIP), and its overexpression reduces MMP-10 reporter activity in hepatic stellate cells. | PMID:16054593 | Biochemical and biophysical research communications |
| 2010 | Medium | MMP-10 transcription in endothelial cells is induced by VEGF in a time- and dose-dependent manner; MMP-10 expression is mediated by the Ets-1 transcription factor but not ERP/NET/ELK3, and via PI3K and MAPK signaling pathways. MMP-10 siRNA inhibited VEGF-induced endothelial cell migration and tube formation in vitro, and vessel formation in matrigel plugs in vivo. | PMID:20432469 | Journal of cellular physiology |
| 2011 | Medium | C-reactive protein (CRP) promotes MMP-10 expression and activity in cardiomyocytes via c-Raf/MEK/ERK and JAK1/ERK signaling pathways, with DNA binding sites for AP-1 and STAT3 in the nucleus mediating the effect; blocking ERK1/2 (U0126) or JAK1 (piceatannol) significantly decreased CRP-induced MMP-10 expression. | PMID:22142512 | Cellular signalling |
| 2011 | Medium | β1 integrin signaling via the ERK/MAPK pathway upregulates MMP-10 mRNA and protein expression in human lymphatic endothelial cells, and MMP-10 is required for collagen I-induced lymphatic tubulogenesis; knockdown of MMP-10 impaired tubulogenesis. | PMID:21406228 | Matrix biology |
| 2014 | High | MMP-10 deficiency impairs skeletal muscle regeneration after injury: Mmp10⁻/⁻ muscles displayed reduced endothelial cell recruitment, diminished extracellular matrix proteins, decreased collagen deposition, decreased fiber size, and delayed regeneration. MMP-10 mRNA silencing in vivo reduced muscle regeneration, while recombinant MMP-10 accelerated repair. MMP-10-mediated muscle repair was associated with VEGF/Akt signaling. | PMID:24123596 | Stem cells |
| 2014 | Medium | CXCR4/SDF1-regulated muscle repair is dependent on MMP-10 activity: siRNA silencing of SDF1 or CXCR4 in injured muscles impaired regeneration, and MMP-10 was identified as the downstream effector of this axis. SDF1 ligand addition accelerated repair, and CXCR4 antagonism (AMD3100) delayed it, linking the CXCR4/SDF1 pathway to MMP-10-dependent matrix remodeling in muscle repair. | PMID:24548137 | Stem cells and development |
| 2014 | High | MMP-10 functions are required for efficient tissue repair after hind limb ischemia; Mmp10⁻/⁻ mice showed delayed reperfusion, increased necrosis, and excessive neutrophil/macrophage infiltration. MMP-10 deficiency led to higher Cxcl1 mRNA and protein levels, revealing a transcriptional inhibitory role for MMP-10 on Cxcl1. Injection of MMP-10 into Mmp10⁻/⁻ mice rescued the phenotype. | PMID:25414484 | FASEB journal |
| 2021 | High | During secondary fracture healing, MMP-10 is expressed by hematopoietic cells and is required for cartilage resorption; Mmp10⁻/⁻ mice showed delayed cartilage resorption and TRAP-positive cell accumulation at 14 days post-fracture. The phenotype was rescued by wild-type bone marrow transplant. MMP-10 functions in macrophages to promote proMMP-9 processing and gelatinase activity required for endochondral ossification. | PMID:34173256 | Journal of bone and mineral research |
| 2018 | Medium | MMP10 functions as a thrombolytic and neuroprotective agent in ischemic stroke; recombinant MMP10 reduced infarct size in a thrombin-induced middle cerebral artery occlusion model, and in vitro MMP10 reduced tPA-promoted endothelial ionic permeability, preserved claudin-5, decreased ERK1/2 activation, prevented tPA-mediated neuronal excitotoxicity and calcium influx. These effects were blocked by an anti-MMP10 monoclonal antibody. | PMID:28379489 | Cardiovascular research |
| 2018 | Medium | MMP10 moderates TLR7-induced immune tolerance in skin macrophages: Mmp10⁻/⁻ mice failed to develop hypo-responsiveness to repeated TLR7 (imiquimod) stimulation, with failure to upregulate negative TLR regulators (TNFAIP3, IRAK3) and immunosuppressive cytokines (IL-10, TGFβ1). In vitro, prior IMQ exposure made wild-type BMDMs refractory to re-stimulation but not Mmp10⁻/⁻ macrophages. | PMID:30564235 | Frontiers in immunology |
| 2020 | Medium | Recombinant MMP-10 induces osteogenic, fibrotic, and inflammatory markers in aortic valve interstitial cells (interleukin-1β, α-SMA, vimentin, collagen, BMP-4, Sox9, osteopontin, BMP-9, and Smad 1/5/8) and promotes cell mineralization via Akt phosphorylation; these effects were prevented by TIMP-1 or an anti-MMP-10 antibody. MMP-10 co-localizes with calcification markers (Runx2, SOX9) in stenotic aortic valves. | PMID:32188274 | Arteriosclerosis, thrombosis, and vascular biology |
| 2017 | Medium | MMP10 facilitates clearance of long multiwalled carbon nanotubes (MWCNTs) from lung and moderates macrophage inflammatory activation and survival; Mmp10⁻/⁻ mice showed impaired pulmonary clearance of MWCNTs and reduced macrophage survival, with enhanced caspase-3-dependent cell death and elevated IL-6 and IL-1β in Mmp10⁻/⁻ macrophages. | PMID:28223796 | International journal of nanomedicine |
| 2022 | High | Directed evolution of yeast-displayed TIMP-1 yielded variants highly selective for MMP-3 over MMP-10. Protein crystal structures and models of MMP-3-selective TIMP-1 variants bound to MMP-3 and counter-target MMP-10 showed that structural alterations in N- and C-terminal TIMP-1 domains create favorable interactions with MMP-3 and disrupt unique interactions with MMP-10, defining the binding interface determinants of stromelysin selectivity. | PMID:35101440 | The Journal of biological chemistry |
| 2011 | Medium | CHF1/Hey2 is a direct transcriptional repressor of MMP10: loss or knockdown of CHF1/Hey2 in vascular smooth muscle cells increases MMP10 expression and activity. A 2.5 kb MMP10 promoter region contains 12 E-boxes mediating constitutive activity and CHF1/Hey2 repression; mutation of these E-boxes abolished repression and unmasked an activator function for CHF1/Hey2. | PMID:22079635 | Biochemical and biophysical research communications |
| 2016 | Medium | AJUBA promotes migration and invasion of esophageal squamous cell carcinoma cells by upregulating MMP10 and MMP13 expression through activation of the ERK1/2 signaling pathway; AJUBA knockdown reduced migration/invasion and decreased MMP10/MMP13 levels, while AJUBA overexpression had the opposite effect, both in vitro and in vivo. | PMID:27172796 | Oncotarget |
| 2014 | Medium | YY1 suppresses PDAC invasion and metastasis by downregulating MMP10 in a MUC4/ErbB2/p38/MEF2C-dependent mechanism: YY1 expression negatively correlated with MMP10 levels; YY1 overexpression suppressed invasion/metastasis and reduced MMP10, while YY1 knockdown enhanced them. Luciferase assays and pathway blockage experiments placed MMP10 downstream of YY1/MUC4/ErbB2/p38/MEF2C. | PMID:24884523 | Molecular cancer |
| 2009 | Low | IL-6 regulates MMP-10 expression via the JAK2/STAT3 pathway in lung adenocarcinoma cells: IL-6 moderately reduced MMP-10 mRNA but significantly enhanced MMP-10 protein. The JAK2 inhibitor AG490 blocked both IL-6-induced STAT3 upregulation and the bidirectional IL-6 effects on MMP-10 mRNA and protein levels. | PMID:20032397 | Anticancer research |
| 1997 | Medium | Recombinant murine stromelysin-2 (MMP-10) produced in COS cells is secreted as a proenzyme that undergoes autocatalytic processing upon addition of the organomercurial salt APMA, establishing that MMP-10 is an autocatalytically activatable metalloproteinase. | PMID:9427548 | Gene |
| 2022 | High | MMP10 is required for proMMP-9 processing in macrophages during bone fracture healing; Mmp10⁻/⁻ macrophages showed reduced gelatinase activity and lack of proMMP-9 processing, contributing to impaired cartilage resorption and delayed vascular invasion during endochondral ossification. | PMID:34173256 | Journal of bone and mineral research |
| 2023 | High | MMP10 alleviates non-alcoholic steatohepatitis by promoting M2 macrophage polarization via STAT3 signaling: PPARγ binds the MMP10 promoter and upregulates MMP10 expression upon IL-4 stimulation. MMP10 overexpression activated downstream STAT3 signaling to induce M2 polarization, reducing pro-inflammatory IL-1β and TNF-α and increasing IL-10. MMP10-KO mice showed worse NASH phenotype on HFD. | PMID:37844469 | International immunopharmacology |
| 2022 | Medium | MMP-10 knockdown in hypertrophic chondrocytes decreases expression of Col II, Col X, Runx2, and MMP-13, and significantly increases chondrocyte apoptosis, indicating MMP-10 is required for terminal chondrocyte differentiation and survival during endochondral osteogenesis. | PMID:35818290 | Cartilage |
| 2025 | Low | MMP10 induces Ca²⁺ mobilization in dorsal root ganglion (DRG) neurons through a PAR1-independent mechanism (in contrast to MMP3, MMP8, and MMP9 which act via PAR1), establishing a distinct neuronal signaling pathway for MMP10. | — | bioRxiv |
| 2025 | Medium | Endothelial TRIM35 inhibits MMP10 expression and secretion by promoting K63-linked ubiquitination of RelB, maintaining its nuclear localization to inhibit MMP10 transcription through the non-canonical NF-κB signaling pathway; conditional endothelial TRIM35 knockout leads to increased MMP10 secretion, which drives smooth muscle cell calcification in vascular grafts. | PMID:39865905 | Advanced science |
| 2024 | Medium | NOX5-generated ROS upregulates MMP-10 expression in endothelial cells via the redox-sensitive JNK/AP-1 signaling pathway, promoting endothelial cell migration; NOX5 and MMP-10 silencing prevented this pro-migratory effect, and effects were enhanced by angiotensin II. | PMID:39456453 | Antioxidants |
| 2025 | Medium | Active MMP-10 cleaves nephrin in vitro, contributing to podocyte injury; in vivo, MMP-10 knockout mice showed less albuminuria and reduced pro-inflammatory/pro-fibrotic gene expression in anti-GBM nephritis, and MMP-10 overexpression in podocytes upregulated inflammatory responses to TNF-α while MMP-10 knockdown mitigated inflammation. | PMID:40328459 | Nephrology, dialysis, transplantation |
| 2025 | Medium | SOX9 directly transcriptionally activates MMP10 expression (identified by ChIP-seq), and MMP10 promotes ECM degradation downstream of SOX9 in tracheal fibroblasts via the Wnt/β-catenin signaling pathway; SOX9 overexpression increased and SOX9 siRNA decreased MMP10 expression, fibroblast activation, and ECM deposition. | PMID:38993791 | Genes & diseases |
| 2024 | Medium | A missense variant p.L245P in MMP10 (identified in families with premature myocardial infarction) alters the MMP10-TIMP1 binding interface, reduces total free binding energy, and minimizes the substrate-binding cleft volume (molecular dynamics simulations). In macrophages transfected with the variant, cells were more adherent, less migratory, and secreted higher levels of pro-inflammatory CXCL1 and CXCL8 compared to wild-type MMP10. | PMID:38806571 | Scientific reports |
| 1998 | Medium | SL-2 (MMP-10) in developing human bone is produced in an active form (confirmed by in situ zymography) at sites of resorption in endochondral ossification, the chondro-osseous junction (chondrocytes), and in osteoclasts and mononuclear marrow cells, with associated matrix degradation activity. This differs from SL-1 (MMP-3), which is present predominantly as a latent matrix-bound proenzyme. | PMID:9662124 | Bone |
| 2020 | Medium | Ski associates with the pericentromeric region and promoters of Mmp10 (along with Mmp3 and Mmp13) on chromosome 9 during mitosis, promotes H3K9 tri-methylation at these loci, and is required for transcriptional repression of these genes during M/G1 transition; Ski⁻/⁻ MEFs show increased Mmp activity and derepressed Mmp10 expression. | PMID:32198114 | Journal of molecular biology |
| 2022 | Medium | miR-148/152 family members negatively regulate MMP10; deficiency of any member increases MMP10 (and MMP13) expression, disrupts intestinal barrier, and activates NF-κB signaling in part through MMP10-mediated cleavage of pro-TNF-α into bioactive fragments. Blocking NF-κB exerted a restorative effect only in knockout mice. | PMID:34979166 | Cancer letters |

## Citations

- PMID:15371548
- PMID:15870107
- PMID:16054593
- PMID:19935709
- PMID:20032397
- PMID:20432469
- PMID:21406228
- PMID:22079635
- PMID:22142512
- PMID:22427646
- PMID:23044923
- PMID:23691065
- PMID:24123596
- PMID:24548137
- PMID:24884523
- PMID:25414484
- PMID:25927164
- PMID:27172796
- PMID:27316687
- PMID:28223796
- PMID:28379489
- PMID:30564235
- PMID:32188274
- PMID:32198114
- PMID:34173256
- PMID:34979166
- PMID:35101440
- PMID:35818290
- PMID:37844469
- PMID:38806571
- PMID:38993791
- PMID:39456453
- PMID:39865905
- PMID:40328459
- PMID:9427548
- PMID:9662124
