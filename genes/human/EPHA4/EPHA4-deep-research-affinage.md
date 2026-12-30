---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHA4
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P54764
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 41
citation_count: 43
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EPHA4 (human)

## Current model (mechanistic narrative)

EphA4 is a receptor tyrosine kinase that, upon binding A- and B-class ephrins, clusters and activates a tyrosine-kinase cascade to control cell repulsion, adhesion, cytoskeletal remodeling, and synaptic function across the nervous system and beyond [PMID:12496762, PMID:9259557, PMID:19875447]. Its unusual pan-ephrin promiscuity is structurally explained: ephrin-A5 binding drives conformational change and higher-order clustering reinforced by an LBD–fibronectin receptor-receptor contact, while LBD residues Gln12/Glu14 provide interclass ephrin-B binding [PMID:19875447, PMID:23959867]. Activated EphA4 channels signaling principally into Rho-family GTPase regulation—recruiting Cdk5 to activate the RhoA-GEF ephexin1 [PMID:17143272], engaging the Rac-GAP alpha2-chimaerin via its SH2 domain [PMID:17785182, PMID:17785183, PMID:17911252], and acting through SPAR/Rap1 and PLCgamma1/cofilin—to drive growth-cone collapse, dendritic spine retraction, and actin reorganization [PMID:18094260, PMID:17494698]. In parallel, ligand-activated EphA4 recruits the ubiquitin ligase APC(Cdh1) to degrade GluR1 and downregulates beta1-integrin signaling, linking it to AMPA-receptor homeostasis and synaptic plasticity [PMID:21186356, PMID:17875741]. At the circuit level EphA4 directs axon guidance of corticospinal, limb-motor, and commissural tracts—requiring kinase activity for some tracts but acting kinase-independently (as a ligand) for the anterior commissure—and patterns neural crest and rhombomere/somite boundaries downstream of Krox-20 and Mesp2 [PMID:9789074, PMID:10887087, PMID:11182082, PMID:9425139, PMID:16728472]. EphA4 additionally regulates astrocytic gliosis after injury, glial glutamate transport during LTP, oligodendrocyte myelination via ephexin1/RhoA/ROCK, and is a mediator of amyloid-beta oligomer-induced synaptic dysfunction through c-Abl, antagonized by SORLA [PMID:15537875, PMID:19734893, PMID:24958880, PMID:24658113, PMID:29350423, PMID:29114064]. Outside the nervous system it negatively regulates osteoclast bone resorption, endothelial collateral remodeling, glucagon secretion, and macrophage efferocytosis [PMID:26251403, PMID:31689239, PMID:23983218, PMID:37941008].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0098631 cell adhesion mediator activity, GO:0060089 molecular transducer activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-112316 Neuronal System, R-HSA-392499 Metabolism of proteins, R-HSA-1643685 Disease
- **partners:** EFNA3, CDK5, NGEF, CHN1, PLCG1, FGFR1, SORL1, FCHSD
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2003 | High | EphA4 is enriched on dendritic spines of pyramidal neurons; activation by astrocytic ephrin-A3 induces spine retraction, while inhibiting ephrin/EphA4 interactions or using kinase-inactive EphA4 distorts spine shape, establishing that ephrin-A3/EphA4 signaling controls dendritic spine morphology through neuroglial cross-talk. | PMID:12496762 | Nature neuroscience |
| 1997 | High | EphA4 and EphB1 expressed in migrating neural crest cells mediate repulsive interactions with ephrin-B2 to restrict intermingling of third arch neural crest cells and target them to the correct branchial arch destination; inhibition of EphA4/EphB1 function via truncated receptors causes aberrant migration, and ectopic ephrin-B2 scatters third arch neural crest. | PMID:9259557 | Current biology : CB |
| 1998 | High | EphA4 (Sek1) is required for corticospinal tract formation; EphA4 null mice show major disruptions of the corticospinal tract in the medulla and spinal cord, demonstrating a critical role in establishing corticospinal projections. | PMID:9789074 | Proceedings of the National Academy of Sciences of the United States of America |
| 2004 | High | EphA4 expression is upregulated on astrocytes at spinal cord lesion sites; EphA4-/- mice show reduced astrocytic gliosis and glial scar formation, and EphA4-/- astrocytes fail to respond to inflammatory cytokines (IFN-γ or LIF). Neurons grown on wild-type astrocytes extend shorter neurites than on EphA4-/- astrocytes, but grow longer neurites when astrocyte EphA4 is blocked by monomeric EphrinA5-Fc, establishing EphA4 as a regulator of astrocytic gliosis and axonal inhibition after spinal cord injury. | PMID:15537875 | The Journal of neuroscience |
| 2006 | High | Cdk5 is recruited to EphA4 upon ephrin-A1 activation, leading to tyrosine phosphorylation and activation of Cdk5. Activated EphA4/Cdk5 then enhances activation of ephexin1 (a RhoA GEF) via Cdk5-dependent phosphorylation of ephexin1, leading to RhoA activation and dendritic spine retraction. Cdk5 activity is required for ephrin-A1-triggered spine retraction and mEPSC frequency reduction. | PMID:17143272 | Nature neuroscience |
| 2009 | High | EphA4 in postsynaptic CA1 neurons and ephrin-A3 in astrocytes modulate LTP at the CA3-CA1 synapse by regulating glial glutamate transporter abundance; lack of EphA4 increases glial glutamate transporters, and ephrin-A3 modulates transporter currents in astrocytes. Pharmacological inhibition of glial glutamate transporters rescues LTP defects in EphA4 and ephrin-A3 mutant mice. | PMID:19734893 | Nature neuroscience |
| 2000 | High | EphA4 expressed at higher levels in dorsal versus ventral limb motor axons is required for dorsal/ventral pathway selection; in EphA4 mutant mice, presumptive dorsal motor axons fail to enter the dorsal compartment of the limb and instead join the ventral nerve, resulting in absence of the peroneal nerve. | PMID:10887087 | Development (Cambridge, England) |
| 2001 | High | EphA4 kinase activity is required for corticospinal tract (CST) formation (receptor function), whereas anterior commissure (AC) formation is rescued by kinase-dead EphA4, indicating EphA4 acts as a ligand (kinase-independent) for AC. The cytoplasmic SAM domain is not required for either function. | PMID:11182082 | Neuron |
| 2007 | High | Alpha2-chimaerin, a Rac-specific GTPase-activating protein, binds activated EphA4 via its SH2 domain and mediates EphA4-triggered axonal growth cone collapse by enhancing its GAP activity toward Rac1. Alpha2-chimaerin mutant mice phenocopy EphA4 kinase-dead mice with hopping gait and aberrant midline axon guidance, establishing alpha2-chimaerin as an essential downstream effector of EphA4. | PMID:17785182, PMID:17785183, PMID:17911252 | Neuron / PNAS |
| 2009 | High | Crystal structure of EphA4 ligand-binding domain (LBD) in complex with ephrin-B2 reveals a loose fit of the ephrin-B2 G-H loop in the EphA4 binding channel. Residues Gln12 and Glu14 of EphA4 make surface contacts critical for ephrin-B class (interclass) binding but not ephrin-A binding; mutation of these residues reduces affinity for ephrin-B ligands ~10-fold without affecting ephrin-A affinity, explaining EphA4's unique pan-ephrin binding promiscuity. | PMID:19875447 | The Journal of biological chemistry |
| 2013 | High | High-resolution structures of the complete EphA4 ectodomain and its complex with ephrin-A5 reveal how ligand binding promotes conformational changes in the EphA4 LBD to form higher-order signaling clusters. A previously undescribed receptor-receptor interaction between the EphA4 LBD and membrane-proximal fibronectin domains is functionally important for efficient receptor activation, demonstrated by structure-based mutagenesis. | PMID:23959867 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | EphA4 activation results in decrease of synaptic and surface GluR1 (AMPA receptor subunit) via the ubiquitin-proteasome system (UPS). EphA4, upon ligand-dependent activation and tyrosine phosphorylation, associates with the ubiquitin ligase APC(Cdh1); APC(Cdh1) directly targets GluR1 for proteasomal degradation. Cdh1 depletion abolishes EphA4-dependent GluR1 downregulation and prevents mEPSC amplitude reduction during homeostatic plasticity. | PMID:21186356 | Nature neuroscience |
| 2007 | High | EphA4 activation by ephrin-A3 in hippocampal slices inhibits beta1-integrin signaling: decreases tyrosine phosphorylation of FAK, Pyk2, and Cas, and reduces Cas association with Fyn and Crk. Inhibition of beta1-integrin or Cas function mimics EphA4-induced spine morphological changes, and preventing beta1-integrin inactivation blocks EphA4 effects on spines. | PMID:17875741 | The Journal of cell biology |
| 2003 | High | EphA4 associates with Vsm-RhoGEF (a VSMC-specific RhoA GEF) in quiescent vascular smooth muscle cells. Upon ephrin-A1 stimulation, EphA4 phosphorylates Vsm-RhoGEF on tyrosine, enhancing its GEF activity toward RhoA. Dominant-negative Vsm-RhoGEF or RNAi depletion blocks ephrin-A1-induced actin stress fiber assembly in VSMCs. | PMID:12775584 | Circulation research |
| 2007 | Medium | EphA4 interacts with the PDZ domain of spine-associated RapGAP (SPAR) via its C-terminus, mediating EphA4-dependent inactivation of Rap1 and Rap2. SPAR-mediated Rap1 inactivation (but not Rap2) is critical for ephrin-A-dependent growth cone collapse and decreased integrin-mediated adhesion in neuronal cells. | PMID:18094260 | The Journal of neuroscience |
| 2007 | High | EphA4 activation by ephrin stimulation recruits and activates PLCgamma1 through an SH2 domain interaction requiring EphA4 juxtamembrane tyrosines. PLC activity is required for ephrin-induced spine retraction, and EphA4/PLC signaling modulates the association of cofilin with the plasma membrane, linking EphA4 signaling to actin depolymerization and spine restructuring. | PMID:17494698 | The Journal of neuroscience |
| 2005 | Medium | EphA4 promotes cell adhesion within rhombomeres (in addition to mediating repulsion between rhombomeres); in mosaic zebrafish embryos, EphA4-depleted cells sort away from EphA4-expressing cells, supporting a differential cell adhesion mechanism parallel to repulsion in driving rhombomere boundary formation. | PMID:15797022 | Current biology : CB |
| 1998 | High | Krox-20 transcription factor directly activates EphA4 transcription in rhombomeres 3 and 5 through eight Krox-20 binding sites within a 470 bp enhancer element; mutation of these sites abolishes r3/r5-specific enhancer activity, and ectopic Krox-20 drives ectopic enhancer activation. | PMID:9425139 | Development (Cambridge, England) |
| 2006 | High | GDNF/Ret and ephrin-A/EphA4 signaling cooperate in the same binary motor axon guidance decision (dorsal vs ventral limb); Ret and EphA4 double-mutant mice show enhanced misrouting of LMC(l) axons compared to single mutants, demonstrating epistatic cooperation between these two guidance systems. | PMID:16600854 | Neuron |
| 2005 | High | Trans-activation between EphA4 and FGFRs is mediated by direct protein-protein interactions between the juxtamembrane domain of FGFR1-4 and the N-terminal kinase domain of EphA4. FGFR activation leads to tyrosine phosphorylation of kinase-negative EphA4, and EphA4 activation phosphorylates kinase-negative FGFR1; both receptors mutually potentiate FRS2alpha phosphorylation and MAPK activation. | PMID:16365308 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | Soluble amyloid-beta oligomers (AβOs) activate EphA4 in hippocampal neurons and synaptoneurosomes; EphA4 depletion or a small-molecule inhibitor (rhynchophylline, identified by molecular docking to the EphA4 LBD) blocks AβO-induced EphA4 activation and reverses suppression of LTP in APP/PS1 transgenic mice, establishing EphA4 as a mediator of Aβ-induced synaptic dysfunction. | PMID:24958880 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | EphA4 is upstream of c-Abl kinase activation by amyloid-beta oligomers in hippocampal neurons; AβO-induced EphA4 tyrosine phosphorylation is required for c-Abl activation (no c-Abl activation detected in EphA4-KO neurons exposed to AβOs). EphA4/c-Abl signaling mediates dendritic spine reduction, LTP blockade, and neuronal apoptosis caused by AβOs. | PMID:24658113 | PloS one |
| 2006 | High | Mesp2 transcription factor directly binds to E-box-containing enhancer sequences of Epha4 and activates its transcription in the anterior presomitic mesoderm; forced Mesp2 expression activates EphA4 expression and represses caudal gene Uncx4.1 in somitic cells. | PMID:16728472 | Development (Cambridge, England) |
| 2007 | Medium | EphA4 is localized predominantly on the plasma membrane of axon terminals and dendritic spines (25-40% of terminals and 9-19% of spines labeled) at asymmetric/excitatory synapses in adult rat hippocampus, with dual pre- and postsynaptic localization supporting roles in synaptic plasticity. | PMID:17299751 | The Journal of comparative neurology |
| 2013 | High | EphA4 forward signaling (ephrin-A5/EphA4) is required for targeting type I spiral ganglion neuron afferents to inner hair cells in the cochlea; in EphA4 forward signaling-deficient mice, type I projections aberrantly invade the outer hair cell area. Downstream effectors ephexin-1, cofilin, and myosin light chain kinase act downstream of EphA4 to induce type I neuron growth cone collapse. | PMID:23385583 | Nature communications |
| 2015 | High | EphA4 forward signaling in pancreatic alpha-cells maintains a dense F-actin network that tonically inhibits glucagon secretion; alpha-cell-specific EphA4-/- mice exhibit abnormal glucagon dynamics and less dense F-actin. Stimulation of EphA4 inhibits glucagon secretion while inhibition enhances it, and restoration of EphA4 forward signaling in sorted alpha-cells rescues normal basal glucagon secretion and glucose inhibition of secretion. | PMID:26251403 | Diabetes |
| 2008 | Medium | EphA4 forms a heteroreceptor complex with FGFR1 in glioma cells; EphA4 overexpression enhances FGF2-mediated MAPK and Akt phosphorylation, and increases active Rac1 and Cdc42, promoting cell proliferation and migration. | PMID:18790757 | Molecular cancer therapeutics |
| 2018 | High | Axonal ephrin-A1 activates EphA4 on oligodendrocytes to trigger the ephexin1-RhoA-ROCK-myosin 2 signaling cascade, causing inhibition of oligodendrocyte process extension and reduced myelination. EphA4 knockdown or inhibition at multiple levels of this pathway increases the number of myelin sheaths per oligodendrocyte. | PMID:29350423 | Glia |
| 2017 | High | SORLA (SORL1) directly interacts with EphA4 and attenuates ephrinA1-induced EphA4 clustering and activation; SORLA transgenic mice show decreased EphA4 activation and redistribution to postsynaptic densities, with milder LTP and memory deficits induced by Aβ oligomers. Active EphA4 levels are elevated in human AD brains inversely correlated with SORLA/EphA4 association. | PMID:29114064 | The Journal of experimental medicine |
| 2014 | High | EphA4 shedding (ectodomain cleavage) in limb mesenchyme regulates spinal motor axon guidance: blocking EphA4 cleavage increases full-length EphA4 in limb mesenchyme, which via cis-attenuation reduces effective ephrin-A concentration available to trigger EphA4 forward signaling in motor axons, causing guidance defects. Cleavage-resistant EphA4 on neurons is as effective as wild-type for redirecting motor axons. | PMID:25264256 | Current biology : CB |
| 2020 | High | EphA4 in vascular endothelial cells suppresses pial collateral remodeling and cerebral blood flow recovery after ischemic stroke; endothelial-specific EphA4 deletion (EphA4fl/fl/Tie2-Cre and EphA4fl/fl/VeCadherin-CreERT2) enhances arteriogenic response. EphA4 negatively regulates Tie2 receptor signaling in endothelial cells through p-Akt modulation. | PMID:31689239 | The Journal of clinical investigation |
| 2009 | Medium | EphA4 forward signaling, specifically requiring EphA4 kinase activity, promotes proliferation of cortical progenitor cells during corticogenesis; EphA4-/- cortex has fewer cells and less cell division. EphA4 and ephrin-B1 (expressed in cortical progenitors) bind and initiate signaling, and ephrin-B1 overexpression stimulates division of neighboring cells via EphA4 forward signaling. | PMID:19542359 | Development (Cambridge, England) |
| 2013 | High | EphrinB3-induced EphA4 forward signaling guides both ascending Zic2+/EphA4+ spinal neuron axons and descending corticospinal tract axons using the same molecular mechanism; conditional EphA4 mutant analysis reveals that dorsal funiculus development depends on EphA4 in Zic2+ spinal neurons, not in descending CST axons. | PMID:24360544 | Neuron |
| 2007 | Medium | EphA4 signaling in Xenopus blastulae induces reversible, cell-autonomous loss of adhesion; this is rescued by Nckbeta (Grb4) interaction with EphA4. EphA4 activates xPAK1 in an Nck-dependent manner; xPAK1 GTPase-binding domain sequesters active Cdc42, causing RhoA-GTP downregulation and loss of cell-cell adhesion. | PMID:17215521 | Molecular biology of the cell |
| 2002 | Medium | In early Xenopus embryos, EphA4 catalytic activity inhibits RhoA GTPase (in contrast to activation in neuronal cells); constitutively active XRhoA rescues EphA4-induced loss of cell-cell adhesion, and overexpression of ephexin blocks EphA4-induced dissociation, suggesting an ephexin-dependent or independent pathway to Rho depending on cell context. | PMID:11963655 | Differentiation; research in biological diversity |
| 2014 | High | Crystal structure of a cyclic peptide antagonist (APY) bound to the EphA4 ligand-binding domain shows efficient occupation of the ephrin-binding pocket with a 'closed' loop conformation. Structure-guided optimization yielded APY-βAla8.am with nanomolar EphA4 affinity; this peptide potently inhibits ephrin-induced EphA4 activation in cells and EphA4-dependent neuronal growth cone collapse with high EphA4 selectivity. | PMID:25268696 | ACS chemical biology |
| 2014 | High | EphA4 deficiency in osteoclasts activates beta3-integrin signaling through reduced phosphorylation of tyr-747, which increases binding of stimulatory talin and reduces binding of inhibitory Dok1 to beta3-integrin, in turn activating Vav3 and osteoclast bone resorption activity. EphA4 is thus a negative regulator of osteoclastic activity via this integrin-signaling pathway. | PMID:23983218 | Journal of bone and mineral research |
| 2016 | High | EphA4 is an upstream negative regulator of efferocytosis in macrophages/microglia after brain injury; EphA4 loss enhances efferocytosis by increasing p-ERK and p-Stat6 activity, which upregulates MERTK and Gas6 expression. ERK and Stat6 inhibitors abrogate the efferocytosis enhancement in EphA4 KO cells, establishing an EphA4→ERK/Stat6→MERTK signaling axis. | PMID:37941008 | Journal of neuroinflammation |
| 2017 | Medium | EphA4 acts upstream of Sipa1l3 during eye development in Xenopus; EphA4 deficiency phenocopies Sipa1l3 loss, and rescue experiments show EphA4 is upstream of Sipa1l3. Both proteins inhibit canonical Wnt/beta-catenin signaling (EphA4/Sipa1l3 loss upregulates axin2); inhibiting Wnt/beta-catenin or activating non-canonical Wnt rescues the EphA4-depletion eye phenotype. | PMID:27993984 | Development (Cambridge, England) |
| 2022 | High | EphA4 promotes proliferation of oligodendrocyte precursor cells (OPCs) but reduces maturation to oligodendrocytes and decreases myelin-associated proteins after ischemic stroke; conditional OPC-specific EphA4 knockout improves remyelination and functional recovery. This effect is mediated by the Ephexin-1/RhoA/ROCK signaling pathway. | PMID:35762396 | Glia |
| 2017 | Medium | EphA4 acts as a dependence receptor: in the absence of its ligand ephrin-B3, EphA4 triggers apoptosis in glioblastoma cells. Ephrin-B3 overexpression in GBM inhibits EphA4 pro-apoptotic activity; Ephrin-B3 silencing reduces tumor vascularization and growth in xenograft mice. | PMID:28423606 | Oncotarget |

## Citations

- PMID:10887087
- PMID:11182082
- PMID:11963655
- PMID:12496762
- PMID:12775584
- PMID:15537875
- PMID:15797022
- PMID:16365308
- PMID:16600854
- PMID:16728472
- PMID:17143272
- PMID:17215521
- PMID:17299751
- PMID:17494698
- PMID:17785182
- PMID:17785183
- PMID:17875741
- PMID:17911252
- PMID:18094260
- PMID:18790757
- PMID:19542359
- PMID:19734893
- PMID:19875447
- PMID:21186356
- PMID:23385583
- PMID:23959867
- PMID:23983218
- PMID:24360544
- PMID:24658113
- PMID:24958880
- PMID:25264256
- PMID:25268696
- PMID:26251403
- PMID:27993984
- PMID:28423606
- PMID:29114064
- PMID:29350423
- PMID:31689239
- PMID:35762396
- PMID:37941008
- PMID:9259557
- PMID:9425139
- PMID:9789074
