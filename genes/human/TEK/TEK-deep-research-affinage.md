---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TEK
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q02763
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 31
citation_count: 31
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TEK (human)

## Current model (mechanistic narrative)

TEK/TIE2 is an endothelial receptor tyrosine kinase that governs vascular quiescence, maintenance, and angiogenic remodeling, and is also functionally expressed in pericytes and aortic fibroblasts [PMID:10498691, PMID:18425120, PMID:28719590, PMID:37476204]. The ligand angiopoietin-1 must assemble into at least tetrameric, disulfide-linked multimers to bind and activate TIE2 [PMID:15769741], engaging the receptor at the tip of an arrowhead-shaped ectodomain built from three Ig and three EGF domains through a lock-and-key interaction [PMID:16732286]; ligand-driven dimerization is executed by intermolecular β-sheet formation between membrane-proximal fibronectin type III (Fn3) domains, while Fn2–Fn2 contacts maintain preformed receptor oligomers [PMID:28396439, PMID:28396397]. Activated TIE2 autophosphorylates C-terminal tyrosines that nucleate a multifunctional docking complex: Tyr1100 recruits Grb2, Grb7, Grb14, Shp2 (PTPN11), and the p85 subunit of PI3K [PMID:7478529, PMID:10521483], and Tyr1106 binds the adaptor Dok-R to couple the receptor to migration signaling [PMID:9764820, PMID:12665569]. These inputs drive PI3K/Akt and Erk arms that are spatially partitioned—trans-TIE2 complexes bridged by Ang1 at cell-cell junctions favor Akt and quiescence, whereas ECM-anchored TIE2 at cell-substratum contacts favors Erk and angiogenesis [PMID:18425120]. Downstream, Akt sustains venous endothelial identity by proteasomal stabilization of COUP-TFII and restrains FOXO1 to enforce vascular stability and atheroprotection [PMID:28005008, PMID:37476204]. Angiopoietin-2 is a context-dependent partial agonist/antagonist whose switch is gated by Tie1 ectodomain shedding during inflammation [PMID:16895971, PMID:27548529], and in TIE2-low angiogenic endothelium ANG2 instead signals through integrins to activate FAK and RAC1 independently of TIE2 [PMID:22585576]. TIE2 activity is negatively set by the phosphatase VE-PTP (PTPRB), pharmacologic inhibition of which boosts TIE2/Akt/eNOS/Erk signaling and is protective in ocular neovascularization and ischemic kidney injury [PMID:25180601, PMID:36787763], and by EphA4-mediated suppression of Akt [PMID:31689239]; receptor levels are further controlled by GATA3/laminar-flow-driven transcription and MMP14 ectodomain shedding in sepsis [PMID:29979219]. TIE2 signaling is essential in vivo for endocardial integrity and trabeculation, microvascular maintenance, renal vasa recta formation, and Schlemm's canal development [PMID:10498691, PMID:31112136, PMID:29237738, PMID:27270174]. Gain-of-function somatic mutations such as L914F cause ligand-independent hyperphosphorylation and chronic MAPK activation underlying venous malformations [PMID:19079259, PMID:26319232], whereas loss-of-function TEK alleles cause primary congenital glaucoma through haploinsufficiency of angiopoietin-TEK signaling in anterior chamber vascular development [PMID:27270174].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity, GO:0048018 receptor ligand activity
- **localization:** GO:0005886 plasma membrane, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease, R-HSA-1500931 Cell-Cell communication
- **partners:** ANGPT1, ANGPT2, PTPN11, GRB2, GRB7, GRB14, DOK4, PTPRB
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1995 | Medium | The autophosphorylated TEK/TIE2 kinase domain associates with GRB2 and SH-PTP2 (PTPN11) from endothelial cell lysates in a manner highly dependent on specific tyrosine residues in the TEK C-tail; PI3-kinase and PLCγ were NOT detected as binding partners in this assay. | PMID:7478529 | Oncogene |
| 1997 | Medium | Tie2 protein is tyrosine-phosphorylated (actively signaling) in endothelial cells of both angiogenic tissues (healing wounds, ovary, uterus) and quiescent adult vasculature, indicating dual roles in angiogenesis and vascular maintenance. | PMID:9314838 | Circulation research |
| 1998 | Medium | TEK/Tie2 signals through a novel docking protein Dok-R (now DOKR/DOK4): activated TEK phosphorylates Dok-R via a PTB domain interaction; phosphorylated Dok-R co-immunoprecipitates rasGAP and Nck, and Dok-R is constitutively bound to Crk through its proline-rich tail. | PMID:9764820 | Oncogene |
| 1998 | Medium | The murine Tie2/Tek proximal promoter drives endothelial cell-specific transcription through two positive regulatory elements (U and A) and one inhibitory region (I); element U functions in an endothelial-cell-selective manner and binds distinct protein factors. | PMID:9461528 | The Biochemical journal |
| 1999 | High | Angiopoietin-1 stimulation of TEK recruits five SH2-domain proteins (Grb2, Grb7, Grb14, Shp2, and p85 of PI3K) to a multifunctional docking site at Tyr1100 in the Tek C-tail; mutation of Tyr1100 abolishes Grb2/Grb7 binding and p85/Grb7 phosphorylation in vivo; Ang1-induced Tek signaling activates both cell survival (PI3K-dependent) and migration pathways. | PMID:10521483 | The Journal of biological chemistry |
| 1999 | High | Genetic ablation of both TEK and TIE in mice demonstrates that TEK is absolutely required cell-autonomously for endocardial integrity at E10.5, whereas TEK and TIE are dispensable for initial vasculogenesis but redundantly required for microvasculature maintenance during late organogenesis and in the adult. | PMID:10498691 | Development (Cambridge, England) |
| 2003 | High | Tyr1106 on Tie2 is an Ang1-dependent autophosphorylation site that mediates binding and phosphorylation of Dok-R via its PTB domain; the Dok-R PH domain further contributes to Tie2 binding in a PI3K-dependent manner; Tie2 mutant lacking Tyr1106 fails to restore endothelial cell migration in Tie2-null cells, establishing Tyr1106 as critical for coupling cell migration signaling to Ang1. | PMID:12665569 | Molecular and cellular biology |
| 2005 | High | Angiopoietin-2 acts as a rapidly acting autocrine destabilizer of quiescent endothelium via Tie2; exogenous Ang1, soluble Tie2, and VEGF rescue Ang2-induced endothelial detachment, but soluble Tie2 cannot block autocrine (endogenous) Ang2-mediated detachment, demonstrating an internal autocrine loop mechanism distinct from paracrine Ang2 signaling. | PMID:15687104 | Journal of cell science |
| 2005 | High | Ang1 oligomerization state is critical for Tie2 binding and activation: at least tetrameric (≥4 subunit) multimers mediated by intermolecular disulfide bonds involving Cys41 and Cys54 are required; dimeric and monomeric Ang1 variants lose binding and activation capacity for Tie2. | PMID:15769741 | The Journal of biological chemistry |
| 2006 | High | Crystal structures of the Tie2 receptor ectodomain (alone and in complex with Ang2) reveal that Tie2 contains three (not two) Ig domains folded with three EGF domains into an arrowhead shape; Ang2 binds at the tip via a lock-and-key mechanism with minimal conformational change in either molecule, similar to antibody-antigen recognition; structure-based mutagenesis validated the binding interface. | PMID:16732286 | Nature structural & molecular biology |
| 2006 | Medium | Activation of Tie2 by either Ang1 or Ang2 leads to ligand release from the endothelial cell surface and receptor internalization/degradation; Ang2 is a considerably weaker Tie2 activator than Ang1 and behaves as a partial agonist; Ang1-induced internalization is faster and more pronounced than Ang2-induced internalization. | PMID:16895971 | Journal of cell science |
| 2008 | High | Ang1 bridges Tie2 molecules at cell-cell contacts to form trans-Tie2 complexes, preferentially activating Akt; in isolated cells, ECM-bound Ang1 anchors Tie2 at cell-substratum contacts, preferentially activating Erk; these spatially distinct Tie2 complexes produce differential downstream gene expression profiles linked to vascular quiescence vs. angiogenesis respectively. | PMID:18425120 | Nature cell biology |
| 2008 | High | Somatic TEK mutations (including the frequent L914F substitution and several double mutations in cis) cause ligand-independent TIE2 hyperphosphorylation in vitro; the L914F mutant shows abnormal subcellular localization and retains ligand responsiveness, in contrast to the inherited R849W mutant, indicating mechanistically distinct pathogenic pathways for inherited vs. sporadic venous malformations. | PMID:19079259 | Nature genetics |
| 2008 | Medium | Pericytes express a functionally active Tie2 receptor; Ang1 promotes pericyte survival and migration via Tie2, and Ang2 increases pericyte apoptosis; Tie2 antisense confirmed angiopoietin effects are Tie2-dependent in pericytes. | PMID:18436850 | Investigative ophthalmology & visual science |
| 2012 | High | ANG-2 binds integrins (not Tie2) on TIE2-low angiogenic endothelial cells, inducing FAK phosphorylation (integrin adaptor), RAC1 activation, migration, and sprouting angiogenesis in a TIE2-independent manner; in vivo ANG-2 blockade inhibits FAK phosphorylation in TIE2-low ECs. | PMID:22585576 | The Journal of clinical investigation |
| 2014 | High | VE-PTP (PTPRB) negatively regulates TIE2 by dephosphorylation; inhibition of VE-PTP catalytic activity with AKB-9778 activates TIE2, enhances Ang1-induced TIE2 activation, and stimulates phosphorylation of AKT, eNOS, and ERK in the TIE2 pathway; this is effective even in the presence of high ANG2. | PMID:25180601 | The Journal of clinical investigation |
| 2015 | High | Analysis of 22 TIE2 patient mutations reveals that VM-causing mutations cause defective receptor trafficking and subcellular localization by multiple distinct mechanisms, leading to attenuated ligand response; TIE2 mutations cause chronic MAPK pathway activation, loss of endothelial monolayer integrity due to fibronectin ECM deficiency, and upregulation of the plasminogen/plasmin proteolytic pathway. | PMID:26319232 | Human molecular genetics |
| 2016 | High | TEK mutations in primary congenital glaucoma (PCG) cause haploinsufficiency through multiple protein loss-of-function mechanisms including absence of protein production, aggregate formation, enhanced proteasomal degradation, altered subcellular localization, and reduced ligand responsiveness; hemizygosity for Tek in mice leads to hypomorphic Schlemm's canal and elevated intraocular pressure, demonstrating dose-sensitivity of angiopoietin-TEK signaling in anterior chamber vascular development. | PMID:27270174 | The Journal of clinical investigation |
| 2016 | High | ANG2 acts as a Tie2 antagonist during infection/inflammation (when Tie1 is cleaved by ectodomain shedding), suppressing p-Tie2, activating FOXO1, increasing ANG2 expression (positive feedback), and promoting vascular leakage; under pathogen-free conditions, ANG2 acts as a Tie2 agonist promoting high p-Tie2, low FOXO1, and stable vessel enlargement. Tie1 ectodomain cleavage (induced by infection or TNF-α) switches ANG2 from agonist to antagonist. | PMID:27548529 | The Journal of clinical investigation |
| 2016 | High | Tie2 insufficiency in endothelial cells decreases COUP-TFII protein levels (a key venous identity regulator); Ang1 stimulation increases COUP-TFII in cultured ECs; Tie2 knockdown or blockade of the downstream PI3K/Akt pathway reduces COUP-TFII, which can be reversed by proteasome inhibition, establishing that Tie2 maintains venous EC identity via Akt-mediated proteasomal stabilization of COUP-TFII. | PMID:28005008 | eLife |
| 2017 | High | Ang1 induces Tie2 dimerization and activation via intermolecular β-sheet formation between membrane-proximal Fibronectin type III domain 3 (Fn3) of Tie2; Tie1 Fn3 is structurally similar and compatible with Tie2/Tie1 heterodimerization by the same mechanism; mutagenesis of key Fn3 residues decreases Ang1-induced Tie2 phosphorylation; Fn2–Fn2 interactions maintain preformed Tie2 oligomerization (mutation increases basal phosphorylation); one PCG-associated Tie2 mutation maps to the Fn2–Fn2 interface and disrupts Tie2 clustering/junctional localization. | PMID:28396439 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | Tie2 ECR forms strong dimers in the absence of ligand through membrane-proximal FNIII domains (FNIIIc primarily); two dimer modes are structurally defined; mutagenesis implicates dimer-1 in solution-phase sTie2 dimerization; modeling suggests Ang1 may cross-link Tie2 dimers into higher-order oligomers to explain context-dependent clustering. | PMID:28396397 | Proceedings of the National Academy of Sciences of the United States of America |
| 2017 | High | Pericyte-expressed Tie2 is functional: silencing Tie2 in pericytes produces a pro-migratory phenotype and controls sprouting angiogenesis; Tie2 downstream signaling in pericytes involves Calpain, Akt, and FOXO3A; pericyte-specific Tie2 deletion (Ng2-Cre) transiently delays retinal angiogenesis but leads to a pro-angiogenic phenotype promoting tumor growth. | PMID:28719590 | Nature communications |
| 2018 | High | In sepsis, Tie2 protein is suppressed at two levels: (1) MMP14 (MT1-MMP) cleaves the Tie2 N-terminal ectodomain, generating a soluble fragment (mechanistically demonstrated by MMP14 necessity and sufficiency); (2) at the transcriptional level, laminar flow induces Tie2 mRNA via GATA3, and loss of flow/GATA3 in sepsis reduces Tie2 mRNA; both mechanisms operate in vitro, in mice, and in septic human tissues. | PMID:29979219 | Critical care medicine |
| 2019 | High | Endocardial-specific loss of Tie2 causes mid-gestation lethality with hyperplastic but simplified trabeculae due to reduced endocardial cell proliferation/sprouting; hyperplastic trabeculae result from enhanced cardiomyocyte proliferation associated with upregulation of Bmp10, increased retinoic acid (RA) signaling, and Erk1/2 hyperphosphorylation; inhibition of RA signaling in utero partially rescues the myocardial phenotype. | PMID:31112136 | JCI insight |
| 2020 | High | EphA4 is a negative regulator of Tie2 signaling in vascular endothelial cells: endothelial EphA4 deletion (EphA4fl/fl/Tie2-Cre mice) enhances pial collateral remodeling, cerebral blood flow, and functional recovery after stroke; EphA4-Tie2 crosstalk is mediated through p-Akt regulation. | PMID:31689239 | The Journal of clinical investigation |
| 2020 | Medium | SVEP1 stimulates TEK expression in HUVECs (measured by qPCR); the PCG-associated SVEP1:p.R997C variant abrogates this stimulation, establishing SVEP1 as a transcriptional modifier of TEK expression that contributes to TEK-related PCG penetrance. | PMID:33027505 | Investigative ophthalmology & visual science |
| 2021 | Medium | SIRT7 negatively regulates TEK/TIE2 expression by binding the transcription factor EST-1 and inducing H3K18 deacetylation at the TEK promoter; Co-IP confirmed direct SIRT7-EST-1 interaction; knockdown of EST-1 removes SIRT7-mediated TEK transcriptional repression. | PMID:34797559 | Cellular oncology |
| 2023 | High | VE-PTP (PTPRB) is upregulated in kidney endothelial cells after ischemia-reperfusion injury, inactivating Tie2; genetic deletion of VE-PTP or injection of angiopoietin mimetic Hepta-ANG1 activates Tie2, protects kidneys from IR-AKI, promotes ENTPD1/CD39 expression, and suppresses FOXO1 target genes in the vasculature; a new glomerular endothelial subpopulation emerges with Tie2 activation. | PMID:36787763 | Journal of the American Society of Nephrology : JASN |
| 2023 | High | Endothelial Tie2 (but not Tie1) is atheroprotective: deletion of Tie2 in arterial endothelium increases FOXO1 nuclear localization, endothelial adhesion molecule expression, and immune cell accumulation, promoting atherosclerosis; Tie2 is also expressed in aortic fibroblasts, and its silencing increases inflammation-related gene expression in these cells. | PMID:37476204 | Nature cardiovascular research |
| 2017 | High | TEK/Tie2 (and angiopoietin-1/-2) signaling is required for formation of ascending vasa recta (AVR) in the renal medulla; late gestational deletion of Tie2 or both Ang1 and Ang2 prevents AVR formation, leading to medullary interstitial fluid accumulation, cyst formation, loss of medullary vascular bundles, and impaired urine concentrating ability. | PMID:29237738 | Journal of the American Society of Nephrology : JASN |

## Citations

- PMID:10498691
- PMID:10521483
- PMID:12665569
- PMID:15687104
- PMID:15769741
- PMID:16732286
- PMID:16895971
- PMID:18425120
- PMID:18436850
- PMID:19079259
- PMID:22585576
- PMID:25180601
- PMID:26319232
- PMID:27270174
- PMID:27548529
- PMID:28005008
- PMID:28396397
- PMID:28396439
- PMID:28719590
- PMID:29237738
- PMID:29979219
- PMID:31112136
- PMID:31689239
- PMID:33027505
- PMID:34797559
- PMID:36787763
- PMID:37476204
- PMID:7478529
- PMID:9314838
- PMID:9461528
- PMID:9764820
