---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ARTN
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q5T4W7
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 27
citation_count: 27
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ARTN (human)

## Current model (mechanistic narrative)

ARTN (artemin) is a secreted GDNF-family ligand that functions as a guidance, survival, and trophic factor in the developing and injured nervous system and as a driver of tumor progression [PMID:12160745, PMID:20118197]. Its canonical receptor is the ligand-binding co-receptor GFRα3 (Kd ≈ 3.1 nM), which couples to the cRET receptor tyrosine kinase to transduce signaling [PMID:10583383, PMID:12160745]. In the sympathetic nervous system ARTN, expressed by vascular smooth muscle, acts as a chemoattractant directing neuroblast migration and axonal projection, with concordant defects in ARTN- and GFRα3-deficient mice [PMID:12160745]. In sensory neurons GFRα3 marks predominantly peptidergic C-fibres, and ARTN maintains C-fibre phenotype and conduction after nerve injury and drives long-distance functional axonal regeneration through GFRα3/RET [PMID:17117942, PMID:25918373]. ARTN also sensitizes nociceptors by enhancing TRPV1 currents and by upregulating nicotinic acetylcholine receptor subunits in trigeminal ganglion neurons [PMID:26270588, PMID:24886596]. Beyond RET, ARTN binds NCAM directly as an alternative receptor required for neuritogenesis, and exhibits bidirectional cross-talk with the TrkA pathway [PMID:30853893, PMID:32319659]. In cancer, ARTN promotes oncogenicity, survival, EMT, cancer stem-cell expansion, angiogenesis, and therapy resistance across multiple carcinomas, acting through AKT, BCL-2, TWIST1, p44/42 MAPK/CDH2, AKT/mTORC1, and KRAS-dependent programs [PMID:20118197, PMID:23095743, PMID:23185544, PMID:34422665, PMID:36471885, PMID:38958711], and its expression is induced by estrogen, HER2 signaling, and HIF-1α-mediated hypoxia and repressed by miR-223 [PMID:20305694, PMID:24737320, PMID:26675549, PMID:21453483]. ARTN secreted by tumor-induced erythroid (Ter) cells activates RET to promote tumor progression and, on CD8+ T cells, drives exhaustion via GFRα3-RET-PI3K/AKT, contributing to immune evasion and resistance to radiation and anti-PD-L1 therapy [PMID:33627484, PMID:41610967].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0060089 molecular transducer activity
- **localization:** GO:0005576 extracellular region
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease, R-HSA-168256 Immune System
- **partners:** GFRA3, RET, NCAM, TRKA/NTRK1
- **complexes:** GFRα3/RET receptor complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2002 | High | Artemin (ARTN) signals through the Ret/GFRα3 receptor complex. In ARTN- and GFRα3-deficient mice, the entire sympathetic nervous system shows similar abnormalities in migration and axonal projection pattern, establishing ARTN as a guidance factor for sympathetic neurons. ARTN is expressed in vascular smooth muscle cells and acts as a chemoattractant: sympathetic neuroblasts migrate and project axons toward ARTN-soaked beads implanted in mouse embryos. | PMID:12160745 | Neuron |
| 1999 | High | Enovin/ARTN is a GDNF family member that signals through GFRα3 (Kd = 3.1 nM) as its preferred ligand-binding receptor, coupled to the cRET protein tyrosine kinase. In vitro, enovin/ARTN stimulates neurite outgrowth and counteracts taxol-induced neurotoxicity in staurosporine-differentiated SH-SY5Y neuroblastoma cells. | PMID:10583383 | European journal of biochemistry |
| 2003 | Medium | ARTN signals through GFRα3/RET receptor complex. In cells lacking RET, ARTN can signal through the neural cell adhesion molecule NCAM in complex with GFRα1, activating Fyn and FAK kinases. Additionally, ARTN in complex with its GFRα can interact with heparan sulphate glycosaminoglycans to activate the Met receptor tyrosine kinase via cytoplasmic Src-family kinases. | PMID:12953054 | Journal of cell science |
| 2006 | Medium | ARTN treatment in adult rats following nerve injury prevented nerve injury-induced changes in histochemistry of peptidergic and IB4-binding populations of small-diameter DRG cells, maintained C-fibre conduction velocity, and maintained C-fibre evoked substance P release in the dorsal horn. GFRα3, the ligand-binding domain of the ARTN receptor, is expressed in 34% of DRG cells, predominantly in the peptidergic C-fibre population; only 30% of GFRα3-expressing DRG cells co-expressed RET. | PMID:17117942 | Journal of the peripheral nervous system : JPNS |
| 2010 | Medium | ARTN stimulates oncogenicity and invasiveness of endometrial carcinoma cells. Forced expression of ARTN increased cell cycle progression, cell survival, anchorage-independent growth, and invasiveness; these effects were mediated by increased expression and activity of AKT1. siRNA depletion or antibody inhibition of ARTN reduced oncogenicity and invasion. | PMID:20118197 | Endocrinology |
| 2010 | Medium | ARTN is an estrogen-inducible gene in mammary carcinoma. Forced expression of ARTN in ER-positive mammary carcinoma cells promoted estrogen-independent growth and resistance to tamoxifen and fulvestrant, mediated by increased BCL-2 expression. Antibody inhibition of ARTN in tamoxifen-resistant cells improved tamoxifen sensitivity. | PMID:20305694 | Oncogene |
| 2010 | Medium | ARTN promotes progression of non-small cell lung carcinoma (NSCLC) by increasing BCL2 expression through transcriptional upregulation. Forced expression of ARTN stimulated survival, anchorage-independent growth, and 3D matrigel growth, as well as migration and invasion of NSCLC cells. Inhibition of BCL2 abrogated the oncogenic properties of ARTN. | PMID:20530713 | Molecular cancer therapeutics |
| 2011 | Medium | ARTN mRNA contains a binding site for miR-223 in its 3'UTR. Co-transfection with mir-223 expression vector and pMIR-ARTN reduced luciferase activity in a dual-luciferase reporter assay, establishing ARTN as a direct target of miR-223. Overexpression of miR-223 decreased ARTN expression and decreased cell migration and invasion in esophageal carcinoma cells. | PMID:21453483 | Journal of biomedical science |
| 2011 | Medium | ARTN promotes cancer stem cell (CSC)-like phenotype in ER-negative mammary carcinoma cells, including mammospheric growth, self-renewal, and expansion of ALDH1+ population. These CSC-promoting effects are mediated by TWIST1 regulation of BCL-2 expression. ARTN expression is enriched in mammospheric vs. monolayer cultures and correlates with BMI1, TWIST1, and DVL1. Acquired resistance to ionizing radiation or paclitaxel was accompanied by increased ARTN expression, and siRNA depletion of ARTN restored sensitivity. | PMID:23095743 | The Journal of biological chemistry |
| 2012 | Medium | ARTN promotes de novo angiogenesis in ER-negative mammary carcinoma through activation of AKT, leading to increased TWIST1 and subsequently VEGF-A expression. ARTN stimulates endothelial cell proliferation, migration, invasion, and 3D matrigel tube formation. Xenograft tumors from ARTN-overexpressing cells showed increased VEGF-A expression and microvessel density. | PMID:23185544 | PloS one |
| 2013 | Medium | Monoclonal antibodies against ARTN completely inhibited ARTN-induced RET and ERK activation in a human neuroblastoma cell line, and blocked capsaicin-induced CGRP secretion from primary rat DRG cultures. Anti-ARTN antibodies produced a partial reversal (41%) of FCA-induced mechanical hypersensitivity in mice, but had no effect on hypersensitivity from partial nerve ligation. | PMID:23603259 | Neuroscience letters |
| 2014 | Medium | ARTN mediates acquired resistance to trastuzumab in HER2-positive mammary carcinoma cells. HER2-activating ligands increased ARTN expression while trastuzumab inhibited it. Forced expression of ARTN decreased trastuzumab sensitivity in vitro and in vivo. Trastuzumab-resistant cells had increased ARTN and an expanded cancer stem cell (CSC) population. ARTN mediated the enhancement of the CSC population via increased BCL-2 expression. | PMID:24737320 | The Journal of biological chemistry |
| 2014 | High | ARTN overexpression in skin of transgenic mice (ART-OE mice) increased mRNA levels of nicotinic acetylcholine receptor (nAChR) subunits α3 (13.3-fold), β3 (4-fold), and β4 (7.7-fold) in trigeminal ganglia, and produced functional nAChR channels. Thermal hyperalgesia in ART-OE mice was blocked by mecamylamine or hexamethonium (nAChR antagonists). This regulation was independent of ARTN-induced increases in TRPV1 or TRPA1. | PMID:24886596 | Molecular pain |
| 2015 | High | Systemic ARTN treatment promotes functional long-distance regeneration of sensory axons (including large myelinated fibers) to the brainstem cuneate nucleus after brachial dorsal root crush in adult rats. ARTN signals primarily through GFRα3 and RET tyrosine kinase. Cell sorting demonstrated that GFRα3 expression is similar in myelinated and unmyelinated adult sensory neurons. Brief trophic support (2 weeks) initiates intrinsic growth programs sustaining regeneration for >3 months. | PMID:25918373 | Proceedings of the National Academy of Sciences of the United States of America |
| 2015 | High | Peripheral artemin (ARTN) overexpression in tongue mucosa (in a mouse model of burning mouth syndrome) increases TRPV1 sensitivity in trigeminal ganglion (TG) neurons innervating the tongue, causing heat hyperalgesia. Neutralizing anti-ARTN antibody reduced the number of GFRα3-positive and TRPV1-positive TG neurons, inhibited the enhanced capsaicin-induced current in TG neurons, and blocked heat hyperalgesia. | PMID:26270588 | Pain |
| 2016 | Medium | ARTN is a hypoxia-responsive factor in hepatocellular carcinoma (HCC); HIF-1α directly activates ARTN transcription. Hypoxia-induced ARTN promotes epithelial-mesenchymal transition (EMT) and expands the CD133+ cancer stem cell (CSC) population via AKT signaling. | PMID:26675549 | Oncotarget |
| 2018 | High | AML cells activate RET signaling via ARTN/GFRα3 and NRTN/GFRα2 ligand/co-receptor complexes. RET-mTORC1 signaling suppresses autophagy and stabilizes leukemogenic drivers such as mutant FLT3. Genetic or pharmacologic RET inhibition impaired AML cell growth, upregulated autophagy, and depleted FLT3. | PMID:29654265 | Leukemia |
| 2019 | Medium | ARTN binds directly to NCAM (neural cell adhesion molecule) and ARTN-induced neuritogenesis requires NCAM expression and activation of NCAM-associated signaling partners, establishing NCAM as an alternative receptor for ARTN. A small peptide agonist (artefin) that interacts with GFRα3 induces RET phosphorylation and mimics ARTN's biological functions (neuroprotection and neurite outgrowth). Biological effects of ARTN and artefin require both NCAM and RET, indicating a complex signaling mechanism. | PMID:30853893 | Frontiers in molecular neuroscience |
| 2020 | Medium | RET activation by ARTN in neuroblastoma (NBLS) cells resulted in RET phosphorylation, and conversely led to cross-phosphorylation of TrkA. NGF activation of TrkA also resulted in RET phosphorylation at Y905, Y1015, and Y1062, inhibited by TRK inhibitor CEP-701, suggesting a physical association between RET and TRK proteins and bidirectional cross-talk between these two receptor pathways. | PMID:32319659 | Oncology reports |
| 2021 | High | Tumor-induced erythroid progenitor cells (Ter cells) promote tumor progression by secreting ARTN, which activates RET signaling. Both ionizing radiation and anti-PD-L1 treatment decreased Ter cell abundance and ARTN secretion in an interferon- and CD8+ T cell-dependent manner. Blockade of ARTN, its signaling partner GFRα3, or depletion of Ter cells augmented antitumor effects of IR and anti-PD-L1 therapies in mice. | PMID:33627484 | Science translational medicine |
| 2021 | Medium | ARTN treatment after hypoxic-ischemic (HI) injury in neonatal rat retina enhances phosphorylation of RET, ERK, and JNK (but not AKT or p38), and protects the immature retina by attenuating microglial activation and astrogliosis. The neuroprotective effect of the TrkB agonist DHF is partially mediated through ARTN, as ARTN neutralizing antibody reversed DHF's protective effect. | PMID:33912011 | Frontiers in molecular neuroscience |
| 2021 | Medium | ARTN promotes oncogenicity and resistance to 5-fluorouracil (5-FU) in colorectal carcinoma (CRC) via p44/42 MAP kinase-dependent expression of CDH2 (N-cadherin). Inhibition of p44/42 MAPK or siRNA depletion of CDH2 reduced oncogenicity and chemoresistance conferred by ARTN; forced CDH2 expression rescued the reduced mesenchymal properties after ARTN depletion. | PMID:34422665 | Frontiers in oncology |
| 2022 | Medium | ARTN promotes migration and invasion of cervical cancer cells through activation of AKT/mTORC1 signaling, leading to enhanced AKT phosphorylation (Ser473), mTOR phosphorylation (Ser2448), and promotion of the epithelial-mesenchymal transition (EMT) cascade. Rapamycin (mTORC1 inhibitor) rescued the EMT phenotype caused by ARTN. | PMID:36471885 | Journal of oncology |
| 2024 | Medium | ARTN promotes TNBC progression by inducing CD8+ T cell exhaustion (upregulated PD-1/Tim-3, increased TGF-β/IL-10) via GFRα3-RET-PI3K/AKT signaling axis on CD8+ T cells. Co-IP confirmed ARTN binding to GFRα3-RET on CD8+ T cells. Knockdown of GFRα3 or RET, or RET inhibitor treatment, reversed ARTN-induced T cell exhaustion in vitro and in vivo. | PMID:41610967 | Cellular signalling |
| 2024 | Medium | ARTN-mediated activation of GFRA3 in gastric cancer cells induces EMT phenotypes, migration, and invasion via KRAS downstream signaling (PI3K/AKT and ERK). KRAS inhibitor treatment attenuated the effects of the ARTN-GFRA3 axis. | PMID:38958711 | Neoplasma |
| 2011 | Medium | Repeated acetyl-L-carnitine (ALCAR) administration increased ARTN levels in spinal cord, hippocampus, and prefrontal cortex and induced antidepressant-like effects via the ARTN/GFRα3/RET pathway. Acute intracerebroventricular ARTN injection produced dose-dependent antidepressant-like effects. Gene knockdown of ARTN or GFRα3 fully prevented ALCAR's antidepressant effectiveness. Both ARTN and ALCAR induced phosphorylation of RET. | PMID:21590285 | Psychopharmacology |
| 2011 | Medium | Recombinant ARTN is an exceptionally stable polypeptide dimer. Multiple freeze-thaw cycles, incubation at up to 90°C for 0.5 h, prolonged storage at 4°C, and exposure to varying pH, salt concentration, and additives had no measurable effect on ARTN biological activity. Partial removal of nine N-terminal amino acids did not importantly affect the ARTN signaling response. | PMID:21892665 | Applied biochemistry and biotechnology |

## Citations

- PMID:10583383
- PMID:12160745
- PMID:12953054
- PMID:17117942
- PMID:20118197
- PMID:20305694
- PMID:20530713
- PMID:21453483
- PMID:21590285
- PMID:21892665
- PMID:23095743
- PMID:23185544
- PMID:23603259
- PMID:24737320
- PMID:24886596
- PMID:25918373
- PMID:26270588
- PMID:26675549
- PMID:29654265
- PMID:30853893
- PMID:32319659
- PMID:33627484
- PMID:33912011
- PMID:34422665
- PMID:36471885
- PMID:38958711
- PMID:41610967
