---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/BMAL1
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: O00327
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 49
citation_count: 49
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for BMAL1 (human)

## Current model (mechanistic narrative)

BMAL1 is the obligate positive-arm transcription factor of the mammalian circadian clock, functioning as a pioneer-like factor that binds nucleosomes, promotes rhythmic chromatin opening with H2A.Z incorporation, and enables time-of-day binding of other transcription factors to generate genome-wide rhythmic output [PMID:24395244]. Its rhythmic transcription is itself sustained by a REV-ERB/ROR (RRE) element feedback loop that confers resistance to perturbation of the core E-box oscillation [PMID:35999195], while promoter CpG methylation can silence BMAL1 expression entirely [PMID:24103761]. BMAL1 activity and abundance are tightly tuned by post-translational control: GSK3β phosphorylates Ser17/Thr21 to prime ubiquitin-proteasomal degradation downstream of dopamine D2 receptor signaling [PMID:20049328], S6K1 phosphorylation of Ser42 drives promoter dissociation and an EZH2-dependent repressive chromatin switch [PMID:35338256], synaptic Ser42 phosphorylation gates CaMKIIα-dependent hippocampal LTP [PMID:37878694], and BMAL1 protein is stabilized by a necdin–SGT1–HSP90 chaperone module [PMID:32667666]. As a transcription factor BMAL1 directly drives diverse tissue programs, activating metabolic and drug-handling targets including Dgat2, Cyp3a11, Sult1a1, and an intestinal Dbp/Rev-erbα→Mrp2 cascade [PMID:34493722, PMID:31633069, PMID:30064996, PMID:31244920], and controlling cell-cycle, survival, and differentiation genes such as CDK1/CCNA1 in endothelial cells, MITF in melanocytes, and hedgehog effectors Ptch1/Ihh in chondrocytes [PMID:37052172, PMID:34160901, PMID:31747713]. Beyond canonical CLOCK partnership, BMAL1 forms a non-canonical, diurnally regulated heterodimer with HIF2A—whose structure was resolved by cryo-EM—to stabilize HIF2A and drive the rhythmic hypoxic target AREG [PMID:40269168], and it acts upstream of HIF1α in hepatic and skeletal-muscle hypoxia and glucose-metabolism programs [PMID:39106859, PMID:40127275]. BMAL1 also performs transcription-independent functions: it stabilizes heterochromatin at LINE1 loci to suppress the cGAS-STING pathway during aging [PMID:35286396] and sequesters MYH9 to modulate MRTF-SRF cytoskeletal signaling and melanoma cell state [PMID:38245503]. These activities underlie cell-type-specific roles spanning macrophage mitochondrial metabolism and RhoA-dependent phagocytosis [PMID:32396064, PMID:31900362], astrocyte BAG3-mediated protein clearance and endolysosomal function [PMID:37315555, PMID:37155839], skeletal-muscle control of sleep amount [PMID:28726633], oligodendrocyte precursor proliferation and myelination [PMID:37657440], and dopaminergic neuron survival [PMID:38032732].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140110 transcription regulator activity, GO:0003677 DNA binding, GO:0140313 molecular sequestering activity
- **localization:** GO:0005634 nucleus, GO:0000228 nuclear chromosome, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-9909396 Circadian clock, R-HSA-74160 Gene expression (Transcription), R-HSA-4839726 Chromatin organization, R-HSA-1430728 Metabolism, R-HSA-8953897 Cellular responses to stimuli, R-HSA-168256 Immune System
- **partners:** CLOCK, HIF2A, HNF4A, MYH9, NDN, SGT1, RELA
- **complexes:** CLOCK:BMAL1 heterodimer, BMAL1-HIF2A heterodimer

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2010 | High | GSK3β phosphorylates BMAL1 specifically on Ser17 and Thr21, priming it for ubiquitylation and proteasomal degradation. In the absence of GSK3β-mediated phosphorylation, BMAL1 is stabilized. Dopamine D2 receptor signaling via the Akt-GSK3β pathway regulates BMAL1 stability and circadian gene expression amplitude in striatal neurons. | PMID:20049328 | PloS one |
| 2014 | High | CLOCK:BMAL1 heterodimer functions as a pioneer-like transcription factor: it binds to nucleosomes, promotes rhythmic chromatin opening (including incorporation of histone variant H2A.Z), and enables rhythmic binding of other transcription factors at adjacent sites, thereby driving genome-wide heterogeneous transcriptional output. | PMID:24395244 | Genes & development |
| 2020 | High | BMAL1 functions as a metabolic checkpoint in macrophages: upon M1 inflammatory stimulation, myeloid-specific Bmal1 KO renders macrophages unable to sustain mitochondrial function, enhancing succinate dehydrogenase (SDH)-mediated ROS production and HIF-1α-dependent metabolic reprogramming. This Bmal1-HIF-1α regulatory loop controls macrophage effector functions and tumor microenvironment. | PMID:32396064 | eLife |
| 2025 | High | BMAL1 forms a transcriptionally active heterodimer with HIF2A (a non-canonical partner) in a diurnal manner to regulate myocardial hypoxic response. Cryo-EM structure of the BMAL1-HIF2A-DNA complex reveals structural rearrangements within BMAL1 that enable circadian-hypoxia cross-talk. BMAL1 enhances HIF2A transcriptional activity and stabilizes the HIF2A protein. Amphiregulin (AREG) is identified as a rhythmic target of this complex, critical for daytime variations in myocardial injury. | PMID:40269168 | Nature |
| 2018 | High | The nuclear receptor HNF4A strongly transrepresses the transcriptional activity of the CLOCK:BMAL1 heterodimer and maintains cell-autonomous circadian oscillations in a tissue-specific manner in liver and colon cells. Genome-wide ChIP-seq reveals co-occupancy of HNF4A and CLOCK:BMAL1 at metabolic genes, defining a feedback loop in tissue-specific oscillators. | PMID:30530698 | Proceedings of the National Academy of Sciences of the United States of America |
| 2022 | High | BMAL1 plays a transcription-independent role in stabilizing heterochromatin to prevent activation of the LINE1-cGAS-STING pathway. In senescent primate mesenchymal progenitor cells (MPCs), BMAL1 binding to LINE1 loci is decreased, leading to heterochromatin destabilization and aberrant LINE1 transcription, accelerating aging phenotype. | PMID:35286396 | Nucleic acids research |
| 2015 | High | BMAL1 in chondrocytes directs circadian expression of catabolic, anabolic, and apoptotic genes critical for cartilage homeostasis. Loss of chondrocyte BMAL1 reduces phosphorylated SMAD2/3 and NFATC2, decreases expression of Sox9, Acan, and Col2a1, and increases p-SMAD1/5 levels, causing progressive cartilage degeneration. | PMID:26657859 | The Journal of clinical investigation |
| 2020 | High | BMAL1 regulates macrophage actin cytoskeletal organization, motility, and phagocytosis via a RhoA-dependent mechanism. BMAL1-/- macrophages show reduced phosphocofilin, increased active RhoA, altered cell morphology and increased motility. BMAL1 controls a network of 148 cell movement genes within 100 kb of high-confidence BMAL1 binding sites, including 29 genes impacting RhoA expression or activation. RhoA inhibition restores phagocytic phenotype. | PMID:31900362 | Proceedings of the National Academy of Sciences of the United States of America |
| 2023 | High | BMAL1 rhythmically localizes to hippocampal synapses in a manner dependent on its phosphorylation at Ser42 (pBMAL1-S42). Synaptic pBMAL1(S42) regulates autophosphorylation of CaMKIIα and circadian rhythms of CaMKIIα-dependent molecular interactions and LTP, but not global rest/activity behavior. | PMID:37878694 | Science advances |
| 2018 | Medium | P2-HNF4α (an alternative isoform induced in hepatocellular carcinoma) represses BMAL1 (ARNTL) expression and causes nuclear-to-cytoplasmic re-localization of P1-HNF4α. Forced BMAL1 expression in HNF4α-positive HCC prevents tumor growth in vivo. | PMID:30341289 | Nature communications |
| 2020 | High | Necdin stabilizes BMAL1 protein through SGT1-HSP90 chaperone machinery. Necdin interacts with BMAL1 (N-terminal fragment) and SGT1 (C-terminal fragment) as identified by yeast two-hybrid screening. Depletion of necdin or SGT1/HSP90 leads to BMAL1 degradation via the ubiquitin-proteasome system, altering clock gene expression and circadian rhythms. | PMID:32667666 | Nucleic acids research |
| 2014 | Medium | BMAL1 deficiency leads to increased mTORC1 activity both in vivo and in cell culture. mTORC1 inhibition with rapamycin increases lifespan of Bmal1-/- mice by 50%, placing BMAL1 as a negative regulator of mTORC1 signaling upstream of aging control. | PMID:24481314 | Aging |
| 2022 | High | The RRE-mediated feedback regulation of Bmal1 (rhythmic transcription driven by REV-ERB/ROR elements) underpins the E-box-mediated core oscillation. Deletion of RRE elements in mutant mice produced apparently normal rhythms but made circadian period and amplitude more susceptible to disturbance of CRY1 protein rhythm, demonstrating that rhythmic Bmal1 transcription confers perturbation resistance to the clock. | PMID:35999195 | Nature communications |
| 2019 | High | BMAL1 coordinates circadian MRP2 expression in the intestine by directly activating transcription of Dbp and Rev-erbα through E-box elements in their promoters, which in turn regulate Mrp2 via a D-box element. BMAL1 also negatively regulates E4BP4 (a Mrp2 repressor) via Rev-erbα, generating diurnal Mrp2 expression and time-dependent drug pharmacokinetics. | PMID:31244920 | Theranostics |
| 2019 | High | BMAL1 regulates circadian Cyp3a11 expression by directly activating Hnf4α and Dbp transcription via E-box elements. Cellular regulation of Cyp3a11 by BMAL1 is Dbp- and HNF4α-dependent, as Dbp activates and Hnf4α activates Cyp3a11 transcription via a D-box and DR1 element respectively in the Cyp3a11 promoter. | PMID:31633069 | Communications biology |
| 2018 | Medium | BMAL1 activates Sult1a1 transcription by directly binding an E-box element (-571 to -554 bp) in the Sult1a1 promoter, controlling circadian expression and activity of the sulfotransferase enzyme. | PMID:30064996 | Drug metabolism and disposition |
| 2018 | Medium | CLOCK and BMAL1 cooperate to upregulate RHOA expression by inhibiting CUL3-mediated ubiquitination, and activate RHOA by reducing its interaction with RhoGDI. Consequently, CLOCK:BMAL1 controls the RHOA-ROCK-cofilin pathway, altering F-actin/G-actin dynamics and promoting cancer cell proliferation, migration, and invasion. | PMID:30287810 | Experimental & molecular medicine |
| 2016 | High | Hepatic BMAL1 controls lipoprotein production and biliary cholesterol excretion by regulating expression of Mtp and Abcg5/Abcg8 via Shp and Gata4. BMAL1 deficiency reduces SHP (increasing MTP and lipoprotein secretion) and reduces GATA4 (diminishing ABCG5/8 expression and biliary cholesterol excretion). Forced SHP or GATA4 expression rescues respective phenotypes. | PMID:27721414 | Nature communications |
| 2021 | High | BMAL1 directly transactivates the Dgat2 gene (encoding triacylglycerol synthesis enzyme DGAT2) via direct binding to an E-box in the promoter, promoting dietary fat absorption. Intestinal Bmal1 deficiency impairs lipid resynthesis and reduces fat secretion; Rev-erbα deficiency (enhancing BMAL1 activity) exacerbates this. | PMID:34493722 | Nature communications |
| 2022 | High | S6K1 phosphorylates BMAL1 at serine 42, causing its dissociation from the Adipoq promoter. This leads to EZH2 recruitment and H3K27me3 modification of the Adipoq promoter, suppressing adiponectin expression. Fasting inactivates S6K1, triggering an EZH2-to-BMAL1 transcriptional switch that promotes adiponectin expression. | PMID:35338256 | Experimental & molecular medicine |
| 2023 | High | Astrocyte-specific BMAL1 deletion induces Bag3 expression, a chaperone critical for macroautophagy, enhancing astrocyte phagocytosis of alpha-synuclein and tau in a BAG3-dependent manner. Astrocyte Bag3 overexpression is sufficient to mitigate alpha-synuclein spreading in vivo, placing BMAL1 upstream of BAG3-mediated protein clearance. | PMID:37315555 | Neuron |
| 2023 | High | BMAL1 deletion in astrocytes influences endolysosomal function, autophagy, and protein degradation dynamics in a cell-autonomous manner. Bmal1-deficient astrocytes exhibit increased endocytosis, lysosome-dependent protein cleavage, and accumulation of LAMP1- and RAB7-positive organelles in vitro; astrocyte-specific Bmal1 KO brains show accumulation of autophagosome-like structures in vivo by electron microscopy. Transcriptional dysregulation of lysosome function pathways occurs independently of TFEB activation. | PMID:37155839 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | High | BMAL1 cell-autonomously regulates astrocyte activation (astrogliosis) and inflammatory gene expression. Astrocyte-specific Bmal1 deletion induces astrocyte activation in vitro and in vivo, mediated in part by suppression of glutathione-S-transferase signaling. Loss of astrocyte BMAL1 promotes neuronal death in vitro. | PMID:30282019 | Cell reports |
| 2017 | High | BMAL1 expression in skeletal muscle is both necessary and sufficient to regulate total sleep amount. Restoring Bmal1 only in skeletal muscle of Bmal1-KO mice rescued sleep-amount phenotypes; muscle-specific Bmal1 KO reproduced them. Overexpression of skeletal-muscle Bmal1 reduced the recovery response to sleep loss. | PMID:28726633 | eLife |
| 2023 | High | Bmal1 inhibits axon regeneration of dorsal root ganglia neurons by acting as a gatekeeper of neuroepigenetic responses to axonal injury, limiting Tet3 expression and restricting 5-hydroxymethylcytosine (5hmC) modifications at regeneration-associated genes. Conditional neuronal Bmal1 deletion enhances axon regeneration in vitro and in vivo. Diurnal oscillation of Tet3 and 5hmC in DRG neurons corresponds to time-of-day effect on axon growth potential. | PMID:37620297 | Nature communications |
| 2019 | Medium | BMAL1 directly binds the MITF promoter and transcriptionally regulates its expression, which positively influences melanin synthesis. BMAL1 overexpression increases MITF and melanin levels in human melanocytes/melanoma cells and protects against UVB-induced DNA damage. | PMID:34160901 | Pigment cell & melanoma research |
| 2024 | High | BMAL1 directly regulates neuronal survival in dopaminergic (TH+) neurons of the substantia nigra pars compacta in a cell-autonomous manner. Pan-neuronal or TH neuron-specific Bmal1 deletion caused spontaneous TH+ neuron loss. Transcriptomics revealed dysregulation of oxidative phosphorylation and Parkinson disease pathways. | PMID:38032732 | JCI insight |
| 2021 | Medium | BMAL1 transcriptionally regulates Rab27a (a key exosome secretion gene) via luciferase assay, promoting exosome release from colorectal cancer cells and facilitating cancer cell migration. | PMID:34727291 | Molecular biology reports |
| 2022 | Medium | Polyamines stimulate BMAL1 and REV-ERBα protein synthesis at the translational level through enhancement of ribosomal shunting within the 5'-UTR of their mRNAs. In polyamine-reduced cells, BMAL1 synthesis is reduced and circadian period is lengthened. | PMID:33525630 | International journal of molecular sciences |
| 2019 | Medium | BMAL1 (ARNTL) associates with telomere DNA in a rhythmic/diurnal fashion in zebrafish and mice, and controls a circadian rhythm in TERRA (Telomeric Repeat-containing RNA). BMAL1-dependent H3K9me3 rhythm at telomeres is lost in aged animals, linking BMAL1 to telomere heterochromatin maintenance. | PMID:31634367 | PloS one |
| 2021 | Low | BMAL1 dephosphorylation by protein phosphatase 4 (PPP4) participates in modulating circadian timing and determines the pace of the circadian clock (as reviewed based on findings by Klemz et al.). | PMID:34341001 | Genes & development |
| 2025 | High | A small molecule (CCM) targeting the PASB domain cavity of BMAL1 causes expansion of the cavity, conformational changes in the PASB domain, and alters BMAL1 function as a transcription factor. CCM induces dose-dependent alterations in PER2-Luc oscillations and downregulates inflammatory and phagocytic pathways in macrophages. Crystal/structural and biochemical studies validate selectivity. | PMID:40133642 | Nature chemical biology |
| 2020 | Medium | BMAL1 directly interacts with NF-κB p65 (RelA) subunit in theca cells and negatively regulates PI3K/NF-κB signaling, thereby controlling steroidogenesis-associated gene expression including Lhcgr, Hsd3β2, and Cyp17a1. | PMID:33112769 | Reproduction |
| 2019 | Medium | BMAL1 (ARNTL) acts as a transcription factor that suppresses NPC cell proliferation and enhances cisplatin sensitivity by directly binding the CDK5 promoter and activating CDK5 transcription, as validated by dual luciferase reporter and ChIP assays. CDK5 overexpression reverses the suppressive effects of BMAL1. | PMID:30621723 | Journal of experimental & clinical cancer research |
| 2022 | High | BMAL1 promotes OPC (oligodendrocyte precursor cell) proliferation in a time-of-day-dependent manner. OPC-specific Bmal1 KO disrupts circadian gene expression, proliferation, density, morphology, and migration, leading to thinner myelin and sleep fragmentation. In adults, OPC-specific Bmal1 loss impairs remyelination via changes in OPC morphology and migration. | PMID:37657440 | Neuron |
| 2023 | High | BMAL1 binds the promoters of CCNA1 and CDK1 genes in endothelial cells (by ChIP-seq) and controls their expression, thereby regulating EC cell cycle progression. EC-specific BMAL1 impairment causes angiogenesis defects in neonatal vascular tissues and adult tumor angiogenesis settings. | PMID:37052172 | Cardiovascular research |
| 2024 | High | Hepatic BMAL1 and HIF1α cooperate in the circadian response to hypoxia through shared and distinct regulatory roles. HIF1α accumulation upon hypoxia is temporally regulated and Bmal1-dependent. Loss of both hepatic Bmal1 and Hif1α causes hypoxemia, pulmonary vasodilation (via ERK-eNOS-NO), and mortality in a daytime-dependent manner, resembling hepatopulmonary syndrome. | PMID:39106859 | Cell metabolism |
| 2018 | Medium | LIN28A directly binds the BMAL1 promoter under H. pylori infection and activates BMAL1 transcription. In turn, BMAL1 functions as a transcription factor to enhance expression of proinflammatory TNF-α, promoting gastric inflammation. | PMID:30502053 | EBioMedicine |
| 2022 | Medium | BMAL1 non-canonically sequesters myosin heavy chain 9 (MYH9) to increase MRTF-SRF activity and AP-1 transcriptional signature, shifting melanoma cells from a Sox10-high to Sox9-high mesenchymal/immune-resistant cell state. This occurs independently of BMAL1's transcriptional activity, as a transcriptionally inactive BMAL1 mutant retains this function. | PMID:38245503 | Nature communications |
| 2022 | High | BMAL1 in cerebellar Purkinje cells (PCs) is required cell-autonomously for normal synaptic transmission and dendritic spine maturation. Bmal1 KO in PCs causes enhanced excitatory and inhibitory synaptic transmission, reduced PC firing, aberrant spine density/morphology, hyperactivated mTORC1 signaling, and autistic-like behaviors. Metformin reversal of mTORC1 hyperactivation rescues behavioral and cellular deficits. | PMID:35301425 | Molecular psychiatry |
| 2025 | High | In skeletal muscle during diet-induced obesity, BMAL1 regulates HIF-driven glycolysis and metabolic flexibility. Muscle-specific BMAL1 deficiency impairs early glycolytic steps and worsens glucose tolerance. Genetic HIF1α stabilization in muscle Bmal1-deficient mice restores glucose tolerance and rescues 217/736 dysregulated genes, establishing BMAL1 upstream of HIF1α in muscle glucose metabolism. | PMID:40127275 | Proceedings of the National Academy of Sciences of the United States of America |
| 2019 | Medium | BMAL1 directly activates Ptch1 and Ihh promoters (binding to their promoter regions), regulating hedgehog signaling in mandibular condylar chondrocytes. BMAL1 deficiency impairs sequential chondrocyte differentiation and endochondral ossification; hedgehog signaling activator rescues the short stature phenotype. | PMID:31747713 | Cell proliferation |
| 2022 | Medium | PPAR-γ trans-activates Slc1a5 via a response element in its promoter, driving glutamine/methionine uptake in adipocytes. Impaired PPAR-γ in obesity reduces SLC1A5 and glutamine/methionine, decreasing H3K27ac and H3K4me3 at the Bmal1 promoter and disrupting Bmal1 transcription. | PMID:35198059 | Theranostics |
| 2013 | Medium | DNA methylation of the BMAL1 promoter CpG islands silences circadian BMAL1 expression. Treatment with the demethylating agent 5-aza-2'-deoxycytidine recovers BMAL1 expression and circadian oscillation. Reporter gene assays confirm that transcriptional machinery for BMAL1 is active, and methylation (not promoter dysfunction) is the cause of silencing. | PMID:24103761 | Biochemical and biophysical research communications |
| 2020 | Medium | BMAL1 promotes mitophagy via SIRT1 to alleviate myocardial injury in sepsis. BMAL1 knockdown inhibits SIRT1 and mitophagy-associated proteins; SIRT1 overexpression partially reverses effects of BMAL1 knockdown, placing BMAL1 upstream of SIRT1 in a pro-mitophagy pathway in cardiomyocytes. | PMID:38678672 | International immunopharmacology |
| 2024 | Medium | BMAL1 overexpression reduces YAP transcriptional activity and inhibits the Hippo signaling pathway in renal tubular epithelial cells; ChIP-qPCR identifies YAP as a direct BMAL1 target. YAP positively regulates ACSL4, promoting ferroptosis. Inhibiting YAP (by Verteporfin) reverses BMAL1-downregulation-induced ferroptosis. | PMID:39303541 | International immunopharmacology |
| 2021 | Medium | BMAL1 (ARNTL) in EPIYA L-cells is required for rhythmic GLP-1 secretion; L-cell-specific Arntl KO reduces GLP-1 secretion at peak time points and impairs time-dependent GLP-1 release. L-cell Arntl disruption also alters intestinal CD4+ intraepithelial lymphocytes, proinflammatory cytokine expression, and colonic microbiome composition. | PMID:34520858 | Molecular metabolism |
| 2022 | Medium | Circadian rhythm disruption (by melatonin receptor 1/AMPKβ1 pathway perturbation) impairs endochondral bone formation. Mechanistically, melatonin receptor 1 (MTR1) periodically activates AMPKβ1 phosphorylation, which destabilizes CRY1 and triggers BMAL1 expression, coordinating circadian rhythms of chondrocyte proliferation and matrix synthesis. | PMID:35094018 | Cell death and differentiation |
| 2024 | Medium | Circadian disruption causes BMAL1 to suppress MUC4 expression in corneal epithelial cells, contributing to dry eye pathology. BMAL1 silencing reduces MUC4 expression and BMAL1 overexpression increases it in cultured human corneal epithelial cells in vitro. Genetic BMAL1 ablation in mice recapitulates MUC4 deficiency and dry eye disease. | PMID:38956298 | Experimental & molecular medicine |

## Citations

- PMID:20049328
- PMID:24103761
- PMID:24395244
- PMID:24481314
- PMID:26657859
- PMID:27721414
- PMID:28726633
- PMID:30064996
- PMID:30282019
- PMID:30287810
- PMID:30341289
- PMID:30502053
- PMID:30530698
- PMID:30621723
- PMID:31244920
- PMID:31633069
- PMID:31634367
- PMID:31747713
- PMID:31900362
- PMID:32396064
- PMID:32667666
- PMID:33112769
- PMID:33525630
- PMID:34160901
- PMID:34341001
- PMID:34493722
- PMID:34520858
- PMID:34727291
- PMID:35094018
- PMID:35198059
- PMID:35286396
- PMID:35301425
- PMID:35338256
- PMID:35999195
- PMID:37052172
- PMID:37155839
- PMID:37315555
- PMID:37620297
- PMID:37657440
- PMID:37878694
- PMID:38032732
- PMID:38245503
- PMID:38678672
- PMID:38956298
- PMID:39106859
- PMID:39303541
- PMID:40127275
- PMID:40133642
- PMID:40269168
