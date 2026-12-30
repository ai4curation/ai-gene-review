---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHB1
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P54762
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 33
citation_count: 33
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EPHB1 (human)

## Current model (mechanistic narrative)

EphB1 is an ephrin-B-activated receptor tyrosine kinase that, upon ligand engagement and autophosphorylation, assembles phosphotyrosine-dependent adaptor complexes to control cell adhesion, migration, and actin cytoskeletal dynamics [PMID:10205170, PMID:9430661, PMID:12925710]. Activated EphB1 recruits the SH2-adaptor Nck through phospho-Tyr594 to drive JNK activation and cell attachment, and the Nck–paxillin/FAK axis with c-Src-dependent paxillin phosphorylation to promote migration [PMID:9430661, PMID:15107421]; it also engages Grb2/p52Shc and Grb7 through distinct phosphotyrosines (Tyr600/Tyr778, Tyr928) to activate ERK/MAPK and chemotaxis [PMID:12925710, PMID:12223469], and recruits the scaffold Caskin1 via Nck [PMID:23181695]. Forward signaling brakes axon outgrowth by binding the RhoGAP Porf-2 to deactivate Rac1 [PMID:29938386], while PTEN, delivered through NHERF1, antagonizes EphB1-dependent adhesion and chemotaxis [PMID:23118026]. EphB1 is a principal determinant of neural circuit wiring: it functions as the preferred receptor for ephrin-B2 at the optic chiasm, where its kinase-competent forward signaling repels ventrotemporal retinal ganglion cell axons to establish the ipsilateral projection downstream of the Zic2 transcription factor [PMID:12971893, PMID:18524895, PMID:19295152, PMID:22103419], and it directs neural crest migration, dopaminergic pathway specification, and forebrain commissural and long-range cortical axon guidance—the latter cell-autonomously through GABAergic neurons [PMID:9259557, PMID:10066262, PMID:17561836, PMID:26148571, PMID:38345254]. EphB1 localizes to caveolae and is required for caveolae biogenesis by constitutively binding and stabilizing caveolin-1 against ubiquitin-mediated degradation [PMID:16723736, PMID:32238105]. Its abundance and activity are tuned post-translationally—by Cbl-mediated ubiquitination and lysosomal degradation [PMID:18034775], SUMOylation at Lys785 that suppresses PKCγ and tumor growth [PMID:29550816], and neddylation that stabilizes the receptor and enhances kinase activity [PMID:36834826]. Kinase-dependent EphB1 acts as a tumor suppressor: cancer-associated somatic mutations reduce its activity, stability, and ability to compartmentalize cells, and re-expression of EphB1 in silenced leukemia cells enforces a p53-driven DNA-damage/apoptotic program [PMID:25944917, PMID:37527777, PMID:38102712].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005886 plasma membrane, GO:0031410 cytoplasmic vesicle
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease, R-HSA-112316 Neuronal System
- **partners:** EFNB2, EFNB1, NCK1, GRB7, SHC1, SRC, CBL, CAV1
- **complexes:** caveolae

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1999 | High | EphB1 functions as a 'ligand density sensor': engagement with ephrin-B1 at high surface density activates integrin-mediated cell attachment (alphavbeta3 in endothelial cells; alpha5beta1 in transfected HEK cells) without mechanical tethering. Activation-competent but signaling-defective EphB1 point mutants failed to stimulate ephrin-B1-dependent attachment, demonstrating requirement for EphB1 kinase signaling. | PMID:10205170 | The EMBO journal |
| 1998 | High | The adapter protein Nck binds directly to the juxtamembrane region of EphB1 via its SH2 domain, requiring phospho-Tyr594. Ligand (ephrin-B1/Fc) activation of EphB1 recruits Nck to native receptor complexes and activates c-Jun kinase (JNK/SAPK). Mutant EphB1-Y594F blocks Nck recruitment, attenuates JNK activation, and blocks cell attachment responses. | PMID:9430661 | The Journal of biological chemistry |
| 2003 | High | Activated EphB1 recruits adaptor proteins Grb2 and p52Shc, promotes c-Src-dependent tyrosine phosphorylation of p52Shc, and activates MAPK/ERK to drive cell chemotaxis. EphB1 Tyr600 and Tyr778 are required for interaction with c-Src and p52Shc. Phosphorylation of p52Shc by c-Src is required for its recruitment to EphB1 complexes via its phosphotyrosine binding domain. ERK and Src inhibitors abolished EphB1-mediated migration but not adhesion. | PMID:12925710 | The Journal of cell biology |
| 2002 | High | Grb7 binds to the cytoplasmic domain of EphB1 via its SH2 domain in a manner requiring EphB1 autophosphorylation. Tyr-928 of EphB1 is the primary Grb7 binding site. EphB1 can phosphorylate Grb7, and mutations Y928F or Y594F reduced this activity. Co-expression of Grb7 with EphB1 enhanced cell motility, while the Grb7 SH2 domain alone abolished EphB1-stimulated migration. | PMID:12223469 | The Journal of biological chemistry |
| 2001 | Medium | The kinase-inactive EphB6 receptor undergoes transphosphorylation upon ligand (ephrin-B1) stimulation when co-expressed with catalytically active EphB1. EphB1 and EphB6 form a stable hetero-complex; EphB1-induced EphB6 phosphorylation requires EphB1 catalytic activity. The proto-oncogene c-Cbl was identified as a constitutive EphB6-binding protein requiring a functional phosphotyrosine binding domain. | PMID:11713248 | The Journal of biological chemistry |
| 2004 | High | Activated EphB1 induces c-Src-dependent tyrosine phosphorylation of paxillin at Tyr-31 and Tyr-118, and is recruited to paxillin-FAK complexes. Cells expressing paxillin Y31F/Y118F or paxillin ΔLD4 show reduced EphB1-dependent migration. Nck binding site mutation (Y594F) disrupts the Nck-paxillin-EphB1 complex, establishing a signaling complex: EphB1 → Nck → paxillin/FAK → c-Src-mediated paxillin phosphorylation → cell migration. | PMID:15107421 | The Journal of biological chemistry |
| 2006 | Medium | EphB1 receptors localize to caveolae and directly interact with caveolin-1 (Cav-1) upon ligand stimulation. This interaction requires the caveolin-binding motif within the EphB1 kinase domain, which is also required for correct membrane targeting of EphB1. Overexpression of a Cav-1 mutant lacking the scaffolding domain abolishes EphB1-Cav-1 interaction and EphB1-mediated ERK activation. | PMID:16723736 | Journal of cell science |
| 2007 | High | Ligand (ephrin-B1) stimulation of EphB1 leads to Cbl recruitment to EphB1 via Cbl's tyrosine kinase-binding domain, followed by Src-dependent Cbl phosphorylation, EphB1 ubiquitination, and lysosomal degradation of EphB1. Overexpression of wild-type but not the ligase-dead 70Z Cbl mutant enhanced EphB1 ubiquitination and degradation. Kinase-dead EphB1-K652R was resistant to Cbl-mediated degradation. | PMID:18034775 | Traffic (Copenhagen, Denmark) |
| 2003 | High | Ephrin-B2 is expressed at the optic chiasm midline and selectively repels ventrotemporal retinal ganglion cell (RGC) axons that express EphB1. EphB1 is found exclusively in retinal regions giving rise to the ipsilateral projection. EphB1 null mice exhibit a dramatically reduced ipsilateral retinal projection, and blocking ephrin-B2 function in vitro eliminates the inhibitory effect on chiasm cells and abolishes ipsilateral projection in semiintact preparation. | PMID:12971893 | Neuron |
| 1997 | Medium | EphB1 (and EphA4) expressed in migrating third arch neural crest cells interact with ephrin-B2 in second arch neural crest/mesoderm to restrict intermingling and direct targeted migration. Inhibition of EphB1/EphA4 function using truncated receptors leads to abnormal third arch neural crest migration into second and fourth arch territories; ectopic ephrin-B2 overexpression scatters third arch cells. | PMID:9259557 | Current biology : CB |
| 1999 | Medium | EphB1 and its ligand ephrin-B2 are expressed in complementary patterns in midbrain dopaminergic neurons and their targets. Ephrin-B2 selectively inhibits neurite outgrowth and induces cell loss of substantia nigra (but not ventral tegmental) dopaminergic neurons, suggesting EphB1/ephrin-B2 specifies distinct dopaminergic pathways. Ephrin-B2 expression is upregulated by cocaine and amphetamine in adults. | PMID:10066262 | The Journal of neuroscience |
| 2008 | High | Zic2 transcription factor regulates EphB1 expression in retinal ganglion cells. Ectopic delivery of Zic2 into non-VT retinal explants induces EphB1 mRNA and protein expression. The upregulated EphB1 localizes to growth cones and is functional, converting RGC axon behavior from extension onto to avoidance of ephrin-B2 substrates, demonstrating Zic2→EphB1 axis controls ipsilateral projection. | PMID:18524895 | The Journal of neuroscience |
| 2009 | High | EphB1 is specifically required and sufficient to drive the ipsilateral retinal projection. In utero retinal electroporation of EphB1 redirects normally-crossed RGCs to ipsilateral trajectory. EphB2, despite high similarity, is far less efficient. EphB1-EphB2 chimeric receptor analysis reveals that both extracellular and juxtamembrane domains of EphB1 are specifically required for ipsilateral redirection. | PMID:19295152 | The Journal of neuroscience |
| 2011 | High | EphB1 forward signaling (into the EphB1-expressing cell) is specifically required for ipsilateral retinal axon projection; reverse signaling through the EphB1 extracellular domain is not required. Knock-in mice expressing intracellular-truncated EphB1 (EphB1T-lacZ) fail to form the ipsilateral projection, phenocopying the EphB1 null. EphB1 is the preferred receptor for ephrin-B2 (and less so ephrin-B1) at the optic chiasm. | PMID:22103419 | The European journal of neuroscience |
| 2008 | Medium | EphB1 null mice show a 40% decrease in neuron number and volume in substantia nigra pars reticulata (SNr), but not in pars compacta TH+ neurons. EphB1 is expressed in SNr (not SNc) neurons. Loss of EphB1 results in spontaneous locomotor hyperactivity, linking EphB1-dependent SNr development to locomotor function. | PMID:17561836 | The European journal of neuroscience |
| 2012 | Medium | EphB1 recruits scaffold protein Caskin1 via the adaptor Nck: EphB1 activation leads to Nck SH2 binding to phosphotyrosine on EphB1, while Nck SH3 domains interact with the proline-rich domain of Caskin1. This complex formation results in tyrosine phosphorylation of Caskin1 at Tyr296 and Tyr336 (identified by mass spectrometry), and phosphorylation causes structural changes in the Caskin1 SH3 domain detected by CD spectroscopy. | PMID:23181695 | Cell communication and signaling : CCS |
| 2012 | Medium | PTEN is constitutively associated with c-Cbl, protecting Cbl from degradation. EphB1 stimulation triggers PTEN dephosphorylation (~50% on Ser/Thr) and disruption of the PTEN-Cbl complex, requiring PTEN protein phosphatase activity. Both PTEN and Cbl independently translocate to EphB1, with PTEN associating via scaffold protein NHERF1. PTEN lipid phosphatase activity impairs EphB1-dependent cell adhesion and chemotaxis. | PMID:23118026 | FASEB journal |
| 2017 | Medium | EphB1 is upregulated in injured motor neurons and can activate astrocytes through ephrin-B1-mediated stimulation of STAT3. EphB1-induced astrocyte activation produces a protective and anti-inflammatory transcriptional signature distinct from IL-6-induced responses. This EphB1-ephrin-B1-STAT3 pathway is disrupted in human stem cell-derived astrocytes and mouse models of ALS. | PMID:29079839 | Nature communications |
| 2018 | Medium | The RhoGAP protein Porf-2 is an intracellular mediator of EphB1 signaling in axon growth inhibition. EphB1 binds and regulates Porf-2 upon ephrin-B stimulation. The activated EphB1 forward signal deactivates Rac1 through the GAP domain of Porf-2, which inhibits growth cone expansion and brakes axon outgrowth. | PMID:29938386 | Cellular and molecular life sciences : CMLS |
| 2020 | High | EphB1 constitutively interacts with caveolin-1 (Cav-1) in endothelial cells. Ephrin-B1 activation of EphB1 induces EphB1 phosphorylation, uncouples EphB1 from Cav-1, and promotes Src-dependent Cav-1 phosphorylation. Deletion of the CSD-binding motif in EphB1 prevents Cav-1 interaction and Cav-1 phosphorylation. EphB1-/- ECs show markedly reduced Cav-1 expression and caveolae numbers due to Cav-1 ubiquitination and degradation when not bound to EphB1. | PMID:32238105 | Molecular biology of the cell |
| 2021 | High | Tetracycline antibiotics demeclocycline, chlortetracycline, and minocycline inhibit EphB1 kinase activity at low micromolar concentrations by binding to the ATP-binding catalytic domain. Co-crystallization of chlortetracycline with EphB1 confirmed binding to the ATP-binding domain. In vivo, the three-tetracycline combination inhibited EphB1 phosphorylation in brain, spinal cord, and DRG and blocked neuropathic pain in mice. | PMID:33627480 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | Medium | EphB1 expressed in the striatal anlage signals to ephrin-B3 on migrating cortical interneurons and striatal neurons via reverse signaling with opposite effects: in cortical interneurons, EphB1-ephrin-B3 reverse signaling phosphorylates Src and FAK causing repulsion; in striatal neurons expressing ephrin-B3, EphB1 reduces pSrc and pFAK causing cessation of migration. In ephrin-B3 knockout mice, cortical interneurons are misrouted into the striatum and striatal neurons over-migrate. | PMID:25100946 | Frontiers in cellular neuroscience |
| 2015 | Medium | EphB1 intracellular signaling domains are required for corpus callosum and anterior commissure formation. Truncated EphB1/EphB2 mice lacking intracellular domains show partial/complete agenesis of corpus callosum and highly penetrant anterior commissure misprojection, indicating forward (and potentially reverse) intracellular signaling by EphB1/EphB2 is required for forebrain axon guidance. | PMID:26148571 | Developmental neurobiology |
| 2015 | Medium | EphB1 ligand-dependent signaling activates the DNA damage response (DDR) cascade via p53 DNA binding, leading to activation of ATR, Chk1, p53, p21, p38, CDK1(Tyr15) and Bax, and downregulation of HSP27 and Bcl2. In EphB1-methylated AML cells, re-introduction of EphB1 enhanced the DDR cascade and enforced programmed cell death, identifying EphB1 as a tumor suppressor in AML. | PMID:25944917 | Molecular cancer research : MCR |
| 2023 | Medium | Neddylation of EphB1 enhances its kinase activity by preventing its degradation, thereby promoting proliferation, migration, and activation of hepatic stellate cells. EphB1 expression and neddylation are both increased in activated hepatic stellate cells. | PMID:36834826 | International journal of molecular sciences |
| 2023 | High | CRC-associated somatic mutations in EphB1 reduce kinase activity and protein stability. CRC mutant EphB1 receptors inhibit STAT3 and ERK1/2 signaling (contrasting wild-type) and are unable to suppress migration of CRC cells or compartmentalize cells in ephrin-B1 co-culture assays, establishing a kinase-dependent tumor suppressor function. | PMID:37527777 | The Journal of biological chemistry |
| 2018 | Medium | SUMOylation of EphB1 at lysine residue 785 suppresses cell proliferation, anchorage-independent growth, and xenograft tumor growth. SUMOylated EphB1 represses activation of its downstream effector PKCγ. A reciprocal regulatory loop between PKCγ and EphB1 SUMOylation was identified. | PMID:29550816 | Cellular physiology and biochemistry |
| 2024 | Medium | Tumor cell-expressed EPHB1 interacts with platelet-expressed EFNB1 (ephrin-B1) in the liver metastatic niche of pancreatic ductal adenocarcinoma. This contact-dependent EPHB1-EFNB1 interaction activates platelets via reverse signaling through AKT signaling; activated platelets then release serotonin (5-HT) which promotes tumor growth. | PMID:39648610 | Cancer communications (London, England) |
| 2024 | High | EphB1 in GABAergic neurons (not cortical excitatory neurons or endothelial cells) is required for proper long-range cortical glutamatergic axon guidance. Conditional EphB1 knockout in GABAergic cells (Vgat-Cre) reproduces the cortical axon guidance defects of global EphB1 KO, with misguided axon bundles containing co-mingled GABAergic and glutamatergic axons near blood vessels. | PMID:38345254 | Development (Cambridge, England) |
| 2025 | Medium | EphB1 in glutamatergic neurons of the ventral posteromedial thalamic nucleus (VPM) promotes emergence from anesthesia by activating the VPMGlu→primary somatosensory cortex pathway. EphrinB-EphB1 signaling excites VPMGlu neurons through NR2B phosphorylation at Tyr-1472, and disinhibits VPMGlu neurons through ubiquitin-mediated degradation of KCC2; these are identified as two independent mechanisms. | PMID:41348875 | Science advances |
| 2020 | Medium | TGF-β-activated Smad2 transcriptionally upregulates endogenous EphB1 expression in lung cancer cells. Ligand-independent (unphosphorylated) EphB1 promotes epithelial-mesenchymal transition (EMT) by upregulating CDH2 (N-cadherin) and increases migration and invasion, while ligand-dependent (phosphorylated) EphB1 (activated by ephrin-B2) inhibits migration and invasion. | PMID:32368295 | Journal of Cancer |
| 2025 | Medium | EphB1 promotes CREB phosphorylation via PI3K/AKT signaling in a cell-autonomous manner in hypothalamic neurons. EphB1 deficiency reduces hypothalamic CRH and TRH expression, leading to impaired thermogenesis and locomotion (but not food intake), and results in obesity. Intraventricular administration of TRH or CRH suppressed obesity in Ephb1 mutant mice. | PMID:40207393 | Obesity (Silver Spring, Md.) |
| 2023 | Medium | Recurring EPHB1 mutations in colorectal and other cancers alter receptor signaling and cell compartmentalization. Ligand-binding domain mutations (C61Y, R90C, R170W), fibronectin domain mutation (R351L), and kinase domain mutation (D762N) reduce compartmentalization and ligand-induced receptor phosphorylation. Kinase domain mutations R743W and G821R enhance compartmentalization without altered phosphorylation. Phosphoproteome analysis linked reduced-compartmentalization mutants to PI3K pathway/PIK3C2B phosphorylation. | PMID:38102712 | Cell communication and signaling : CCS |

## Citations

- PMID:10066262
- PMID:10205170
- PMID:11713248
- PMID:12223469
- PMID:12925710
- PMID:12971893
- PMID:15107421
- PMID:16723736
- PMID:17561836
- PMID:18034775
- PMID:18524895
- PMID:19295152
- PMID:22103419
- PMID:23118026
- PMID:23181695
- PMID:25100946
- PMID:25944917
- PMID:26148571
- PMID:29079839
- PMID:29550816
- PMID:29938386
- PMID:32238105
- PMID:32368295
- PMID:33627480
- PMID:36834826
- PMID:37527777
- PMID:38102712
- PMID:38345254
- PMID:39648610
- PMID:40207393
- PMID:41348875
- PMID:9259557
- PMID:9430661
