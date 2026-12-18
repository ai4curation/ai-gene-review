---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/KDR
affinage_run_date: 2026-06-10T02:59:49
uniprot_accession: P35968
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 29
citation_count: 29
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for KDR (human)

## Current model (mechanistic narrative)

KDR (VEGFR-2) is a receptor tyrosine kinase that serves as the principal endothelial transducer of VEGF signals driving vascular proliferation, migration, and angiogenesis [PMID:30283071, PMID:10953026]. It exists as pre-formed unliganded dimers that are basally phosphorylated, with ligand binding to extracellular domains 2–3 inducing a transmembrane-domain conformational change that boosts kinase activation; energetically unfavorable homotypic contacts in domains 4–7 enforce monomer re-orientation and suppress ligand-independent firing, and the pathogenic C482R mutant bypasses this restraint by mimicking the ligand-bound dimer [PMID:27052508, PMID:22207738]. Activation requires intracellular tyrosines (notably Y799/Y1173 for growth and PI3K activation, and Y1212 for autophosphorylation) and is potentiated by ligand-independent lysine methylation at Lys1041 adjacent to the activation loop, which enhances tyrosine phosphorylation and is required for angiogenesis and tumor growth in vivo [PMID:12814952, PMID:24300896]. Productive signaling proceeds through PI3K/Akt, MAPK/ERK, and PLC/PKC arms to control endothelial proliferation, survival, and cell-cycle progression [PMID:18719373, PMID:12814952]. Receptor output is shaped by an extensive set of partners: CD146, EMMPRIN/CD147, and neuropilins act as coreceptors that enhance VEGFR-2 phosphorylation and angiogenic responses [PMID:22718841, PMID:25825981, PMID:16621967, PMID:17185751]; heterodimers with VEGFR-1 yield migration and vasorelaxation without proliferation [PMID:22828632]; and CLP24 and CLEC14A balance VEGFR-2 against VEGFR-3 in lymphatic and vascular development [PMID:20439428, PMID:27991863]. Receptor abundance and surface levels are regulated transcriptionally by G13/RhoA/NF-κB and by promoter DNA methylation, by the chaperone PDCL3 against misfolding, by ER E3 ligase RNF121-mediated ubiquitination, and by PKC/serine-1188/1191-dependent down-regulation and agonist-induced internalization [PMID:23664862, PMID:22251800, PMID:26059764, PMID:26602861, PMID:15673613, PMID:17382929]. Beyond angiogenesis, VEGFR-2 mediates Sema3E-driven axonal growth in neurons via a PlexinD1/NRP1 complex independent of VEGF ligands [PMID:20434998], and a germline C482R variant accounts for a substantial fraction of serum soluble VEGFR-2 variance [PMID:25411163].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0060089 molecular transducer activity, GO:0048018 receptor ligand activity
- **localization:** GO:0005886 plasma membrane, GO:0005783 endoplasmic reticulum, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-5653656 Vesicle-mediated transport
- **partners:** FLT1, CD146, BSG, NRP1, NRP2, PDCL3, RNF121, PLXND1
- **complexes:** VEGFR-2/VEGFR-1 heterodimer, VEGFR-2/PlexinD1/NRP1 complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2011 | High | VEGFR-2 forms pre-formed dimers in the absence of ligand when expressed at physiological levels, and these unliganded dimers are phosphorylated. Ligand binding induces a conformational change in the transmembrane domain, resulting in increased kinase domain phosphorylation. The pathogenic C482R VEGFR-2 mutant (linked to infantile hemangioma) promotes ligand-independent signaling by mimicking the structure of the ligand-bound wild-type VEGFR-2 dimer. | PMID:27052508 | eLife |
| 2011 | High | Thermodynamic analysis showed that VEGF-A, VEGF-C, and VEGF-E binding to VEGFR-2 full-length extracellular domain (ECD) is 1.0–1.7 kcal/mol less favorable than binding to the isolated ligand-binding domains 2–3 (D23), consistent with energetically unfavorable homotypic interactions in domains D4–7 that enforce receptor monomer re-orientation and thereby prevent ligand-independent activation. Crystal structures of VEGF-A and VEGF-E with D23 revealed comparable binding surfaces but variation in D23 twist angles. | PMID:22207738 | Blood |
| 2012 | High | VEGFR-1 and VEGFR-2 form heterodimers (VEGFR1-2). Activation of VEGFR1-2 with a synthetic bispecific ligand (VEGF-E/PlGF-1) mediates VEGFR phosphorylation, endothelial cell migration, sustained in vitro tube formation, and vasorelaxation via the nitric oxide pathway, but does NOT mediate proliferation or endothelial tissue factor production (functions controlled by VEGFR-2 homodimers). VEGFR1-2 activation also inhibits VEGF-A-induced prostacyclin release, ERK1/2 phosphorylation, and intracellular calcium mobilization. | PMID:22828632 | Nature communications |
| 2005 | High | Down-regulation of VEGFR-2 is mediated by PKC (non-classical isoforms) and requires at least 39 amino acids in the carboxyl-terminal domain immediately C-terminal to the kinase domain, including serine residues at positions 1188 and 1191. Mutation of these serines compromised ligand-dependent receptor down-regulation. c-Cbl promotes VEGFR-2 phosphorylation but does not mediate ubiquitylation or down-regulation of VEGFR-2. | PMID:15673613 | Molecular biology of the cell |
| 2003 | Medium | Chimeric receptor studies using CSF-1R extracellular domain fused to VEGFR-2 cytoplasmic domain showed selective activation of VEGFR-2 (not VEGFR-1) stimulates endothelial cell growth, migration, and differentiation. Site-directed mutagenesis identified tyrosines 799 and 1173 as required for VEGFR-2-mediated endothelial cell growth and PI3K activation, and tyrosine 1212 (in the carboxyl tail) as required for ligand-dependent autophosphorylation and signaling protein activation. | PMID:12814952 | Annals of the New York Academy of Sciences |
| 2013 | High | VEGFR-2 is methylated at multiple lysine and arginine residues including Lys1041, which is proximal to the kinase domain activation loop. Methylation at Lys1041 is independent of ligand binding and is not regulated by ligand stimulation, but enhances tyrosine phosphorylation and kinase activity in response to ligands. Pharmacological inhibition of methylation or K1041 mutagenesis abrogated VEGFR-2-mediated angiogenesis in zebrafish and tumor growth in mice. | PMID:24300896 | Science signaling |
| 2015 | Medium | Phosducin-like 3 (PDCL3), a chaperone protein, directly interacts with VEGFR-2 and protects it from misfolding and aggregation, thereby regulating its expression level. N-terminal methionine acetylation of PDCL3 is required for this interaction; a PDCL3 mutant unable to undergo acetylation was refractory to hypoxia-induced upregulation. siRNA-mediated silencing of PDCL3 decreased VEGFR-2 expression and VEGF-induced VEGFR-2 phosphorylation, while PDCL3 overexpression increased VEGFR-2 protein. PDCL3 expression is induced by hypoxia. | PMID:26059764 | Angiogenesis |
| 2015 | Medium | RNF121, an ER-localized ubiquitin E3 ligase, recognizes newly synthesized VEGFR-2 in the endoplasmic reticulum and controls its trafficking and maturation. Overexpression of RNF121 promoted VEGFR-2 ubiquitination, inhibited its maturation, and reduced VEGFR-2 cell surface presence. shRNA knockdown of RNF121 reduced VEGFR-2 ubiquitination and increased cell surface VEGFR-2. The RING Finger domain of RNF121 is required for its activity. RNF121 overexpression inhibited VEGF-induced endothelial cell proliferation and angiogenesis. | PMID:26602861 | Traffic (Copenhagen, Denmark) |
| 2012 | High | CD146 directly interacts with VEGFR-2 on endothelial cells and is required for VEGF-induced VEGFR-2 phosphorylation, AKT/p38 MAPKs/NF-κB activation, endothelial cell migration, and microvascular formation. Anti-CD146 antibody (AA98) or CD146 siRNA abrogates VEGFR-2 activation by VEGF. In vivo, VEGF-promoted microvascular formation was impaired in endothelial-specific CD146 knockout mice. | PMID:22718841 | Blood |
| 2015 | Medium | EMMPRIN/CD147 directly interacts with VEGFR-2 extracellular domain and acts as a coreceptor, regulating VEGFR-2 activation by VEGF. Computational docking and mutagenesis studies identified the EMMPRIN binding site at amino acids 195/199 in the extracellular domain close to the cell membrane. EMMPRIN overexpression potentiates VEGFR-2 activation. | PMID:25825981 | Oncotarget |
| 2007 | Medium | VEGF stimulation of endothelial cells induces FLT-1 (VEGFR-1)-mediated internalization of KDR (VEGFR-2) to the nucleus via microtubules and the endocytic pathway, requiring PI3-kinase/AKT activation and receptor phosphorylation (tyrosine activation). KDR deletion mutants in several tyrosine residues showed impaired VEGF-induced internalization. In vitro wounding of endothelial monolayers leads to rapid internalization of VEGF+KDR to the nucleus, which is essential for monolayer recovery. FLT-1 blockade prevents VEGF and KDR activation and internalization, blocking endothelial monolayer recovery. | PMID:17382929 | Experimental cell research |
| 2006 | Medium | Neuropilin-2 (NRP2) interacts with VEGFR-2 in response to VEGF-A and VEGF-C stimulation in primary human endothelial cells. This interaction correlates with enhanced VEGFR-2 phosphorylation threshold. NRP2 overexpression promotes endothelial cell survival induced by VEGF-A and VEGF-C, while siRNA targeting NRP2 inhibits endothelial cell migration induced by these ligands. SEMA3F (a NRP2 ligand) inhibits endothelial cell survival and migration induced by VEGF-A and VEGF-C. | PMID:16621967 | Blood |
| 2006 | Medium | Neuropilin-1 (NP1) and neuropilin-2 (NP2) enhance VEGF121-stimulated VEGFR-2 phosphorylation and VEGF121-induced endothelial cell proliferation. NP1 enhancement of VEGF121 (which does not bind neuropilins) was accompanied by a 10-fold increase in VEGF121 binding affinity to VEGFR-2 and was not associated with formation of new VEGFR-2/NP1 complexes, suggesting that pre-formed spontaneous VEGFR-2/NP1 complexes are sufficient for neuropilin-mediated enhancement. VEGF165 does not stabilize VEGFR-2/NP1 complexes by forming bridges. | PMID:17185751 | FASEB journal |
| 2010 | High | VEGFR-2 is expressed by neurons of the subiculum in the mouse brain and mediates axonal elongation in response to semaphorin 3E (Sema3E), independent of VEGF ligands. VEGFR-2 associates with the PlexinD1/Neuropilin-1 receptor complex and becomes tyrosine-phosphorylated upon Sema3E stimulation. Sema3E triggers VEGFR-2-dependent activation of the PI3K/Akt pathway required for the increase in axonal growth. | PMID:20434998 | Neuron |
| 2013 | High | G protein G13 controls VEGFR-2 expression in endothelial cells through activation of small GTPase RhoA and transcription factor NF-κB, which acts via a specific binding site at position -84 of the VEGFR-2 promoter. Endothelial cell-specific loss of G13 in mice reduces VEGFR-2 expression at sites of angiogenesis, impairs VEGF-A responsiveness, and results in defective retinal angiogenesis and tumor vascularization. VEGFR-2 level normalization rescues the phenotype. | PMID:23664862 | Developmental cell |
| 2012 | Medium | DNA methylation of CpG islands in the KDR promoter region silences VEGFR-2 (KDR) expression. In cell lines where the KDR promoter is hypermethylated, VEGFR-2 is not expressed, and treatment with the DNA demethylating agent 5-Aza-2'deoxycytidine re-induces KDR expression. | PMID:22251800 | BMC cancer |
| 2017 | Medium | RCAN1.4 (Regulator of calcineurin 1, isoform 4) regulates agonist-stimulated VEGFR-2 internalization and establishment of endothelial cell polarity. siRNA-mediated silencing of RCAN1 impaired VEGF-mediated cytoskeletal reorganization, directed cell migration, and sprouting angiogenesis. Adenoviral overexpression of RCAN1.4 increased endothelial cell migration. Morpholino silencing of zebrafish RCAN1.4 orthologue disrupted vascular development. | PMID:28271280 | Angiogenesis |
| 2017 | Medium | Matrix stiffness modulates VEGFR-2 internalization and downstream signaling. Stiffer matrices induce increased VEGFR-2 internalization via actin-mediated contractility (ROCK-dependent), resulting in elevated ERK1/2 phosphorylation and increased cell proliferation. More compliant matrices correlate with increased VEGFR-2 expression and clustering. ROCK inhibition on stiff substrates increased VEGFR-2 clustering and decreased internalization. These stiffness-enhanced VEGF signaling effects are lost at cell confluency. | PMID:29531793 | Convergent science physical oncology |
| 2017 | Medium | Autophagy in glioma stem cells (GSCs) promotes VEGFR-2 (KDR) phosphorylation through ROS-mediated PI3K/AKT pathway activation, independently of VEGF. Rapamycin (autophagy inducer) increased VEGFR-2 phosphorylation and vasculogenic mimicry formation; chloroquine or ATG5 knockdown inhibited VEGFR-2 phosphorylation and vasculogenic mimicry. Neutralization of VEGF by bevacizumab failed to replicate the effect of autophagy inhibition, indicating VEGF-independent KDR activation by ROS. | PMID:28812437 | Autophagy |
| 2008 | Medium | Autocrine VEGF-VEGFR2 (KDR) signaling in glioblastoma cells modulates cell cycle progression and cell viability, involving co-activation of c-Raf/MAPK, PI3K/Akt, and PLC/PKC pathways. Selective blockade of VEGFR2 with inhibitor SU1498 abrogated VEGF-mediated enhancement of astrocytoma cell growth and potentiated ionizing radiation-induced tumor cell death. | PMID:18719373 | Cell cycle (Georgetown, Tex.) |
| 2010 | High | Claudin-like protein 24 (CLP24) interacts with VEGFR-2 and VEGFR-3, attenuates CREB phosphorylation via these receptors, and regulates lymphatic vessel development. Clp24 knockout in mice showed enlarged lymphatic vessels with abnormal smooth muscle cell coating, and the phenotype was aggravated in Vegfr2(+/LacZ) or Vegfr3(+/LacZ) backgrounds. | PMID:20439428 | Genes & development |
| 2014 | Medium | GABARBP (GABA-A receptor-binding protein) directly binds VEGFR-2 and inhibits VEGF-induced VEGFR-2 phosphorylation, thereby blocking activation of downstream PI3K components PDK1, Akt, mTOR, TSC-2, p70S6K, and 4E-BP1. GABARBP overexpression inhibited VEGF-induced endothelial cell proliferation, migration, and tube formation, and decreased VEGF and HIF-1α protein expression. | PMID:24686084 | Cellular signalling |
| 2016 | High | CLEC14A forms a complex with VEGFR-3 in endothelial cells and regulates the balance between VEGFR-2 and VEGFR-3 signaling. CLEC14A knockout results in marked reduction of VEGFR-3 concomitant with increased VEGFR-2 expression and downstream signaling, leading to enhanced angiogenic sprouting and hemorrhage. Blockade of VEGFR-2 signaling suppressed vascular abnormalities in CLEC14A-KO tumor-bearing mice. | PMID:27991863 | The Journal of clinical investigation |
| 2013 | High | Endothelial VEGFR-2 is cooperatively required for both migration and proliferation of lymphatic endothelial cells (LECs), together with VEGFR-3, during the early migration phase of lymphangiogenesis. However, VEGFR-3 is redundant with VEGFR-2 for LEC organization into functional capillaries. Co-neutralization of both VEGFR-2 and VEGFR-3 (but not either alone) completely prevented lymphatic organization in vivo. | PMID:17210781 | FASEB journal |
| 2000 | Medium | VEGF-C signaling through VEGFR-2 works synergistically with VEGF-A in vasculogenesis and hematopoiesis in mouse embryos. In VEGFR-3-deficient embryos, excess VEGF-C signals through VEGFR-2 and induces disturbance of vasculogenesis and hematopoiesis. VEGF-C signals through VEGFR-2 can promote vascular bed formation, and blocking VEGF-C (via VEGFR-3-Fc) in VEGFR-3-deficient embryos suppressed vascular bed formation and partially rescued hematopoiesis. | PMID:11090062 | Blood |
| 2018 | High | Mice heterozygous for Vegfr2 (Flk1) display profound defects in tumor angiogenesis and tumor growth across multiple mouse tumor models (chemical carcinogenesis, B16F0 melanoma, Lewis Lung Carcinoma). Hematopoietic deletion of two Vegfr2 alleles had minimal impact on tumor growth or angiogenesis, demonstrating that endothelial Vegfr2 gene dosage is the critical determinant. Additional deletion of endothelial Fgfr1 and Fgfr2 in Vegfr2 heterozygous mice showed no synergistic effect on tumor growth. | PMID:30283071 | Scientific reports |
| 2000 | High | VEGFR-2 expressed on leukemic cells is functional: VEGF165 induces phosphorylation of VEGFR-2 and increases leukemic cell proliferation via an autocrine loop. VEGF165 also induces MMP-9 expression by leukemic cells and promotes their migration through reconstituted basement membrane. The neutralizing anti-KDR mAb IMC-1C11 inhibited leukemic cell survival and VEGF-induced proliferation and migration in vitro, and blocked human leukemia xenograft growth in vivo. | PMID:10953026 | The Journal of clinical investigation |
| 1998 | Medium | Anti-KDR monoclonal antibodies (generated by hybridoma and phage display) compete equimolarly with VEGF for binding to KDR and inhibit VEGF-induced signaling and mitogenesis in human endothelial cells with similar potency to the anti-mouse VEGFR2 antibody DC101, which blocks VEGF binding to the receptor and inhibits tumor growth through anti-angiogenic mechanism. | PMID:9770111 | Cancer metastasis reviews |
| 2014 | Low | A germline variant rs34231037 (C482R) in KDR explains 23% of the variance in serum soluble VEGFR-2 (sVEGFR-2) concentrations. In a structural context, this C482R mutation in VEGFR-2 promotes ligand-independent signaling by mimicking the ligand-bound active conformation (consistent with FRET structural data from the same variant in a separate study). rs34231037 also predicts changes in sVEGFR-2 in response to pazopanib treatment. | PMID:25411163 | Clinical cancer research |

## Citations

- PMID:10953026
- PMID:11090062
- PMID:12814952
- PMID:15673613
- PMID:16621967
- PMID:17185751
- PMID:17210781
- PMID:17382929
- PMID:18719373
- PMID:20434998
- PMID:20439428
- PMID:22207738
- PMID:22251800
- PMID:22718841
- PMID:22828632
- PMID:23664862
- PMID:24300896
- PMID:24686084
- PMID:25411163
- PMID:25825981
- PMID:26059764
- PMID:26602861
- PMID:27052508
- PMID:27991863
- PMID:28271280
- PMID:28812437
- PMID:29531793
- PMID:30283071
- PMID:9770111
