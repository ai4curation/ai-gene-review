---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP2B2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q01814
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 24
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP2B2 (human)

## Current model (mechanistic narrative)

ATP2B2 (PMCA2) is a plasma-membrane Ca2+-extruding ATPase that sets and shapes cytosolic and luminal calcium across sensory, neuronal, and epithelial tissues, with its subcellular targeting and activity tuned by alternative splicing and partner proteins [PMID:15357414, PMID:20826782, PMID:22252018]. In cochlear and vestibular hair cells PMCA2 resides in stereocilia and pumps Ca2+ into endolymph, acting as the primary determinant of endolymph calcium homeostasis required for mechanotransduction [PMID:15357414]. Its membrane polarity is splice-controlled: a Leu-Ile motif in 'b'-tail variants drives basolateral sorting while the size of the A-site insert directs apical targeting, and the w-insert in the first cytoplasmic loop carries autonomous apical-targeting information further reinforced by PDZ-scaffold interactions with NHERF1/NHERF2 [PMID:16803870, PMID:22252018, PMID:31087002]. The w/a stereociliar variant is largely uncoupled from acute Ca2+ stimulation, enabling constitutive calcium extrusion [PMID:22047666]. Disease-associated missense variants cluster near the Ca2+ pore and ATP:Mg2+ coordination site and impair pump activity, producing both loss- and gain-of-function effects that underlie progressive hearing loss, hair cell degeneration, and neurodevelopmental/cerebellar disorders [PMID:18974863, PMID:20826782, PMID:bio_10.1101_2025.08.25.672202, PMID:37675773]. In Purkinje neurons PMCA2 clears dendritic Ca2+ transients to set firing kinetics and dendritic growth, and is a constituent of the mGluR1-Homer-IP3R1 complex [PMID:17150372, PMID:20083513, PMID:24288624]; in hippocampal interneurons it associates with α7-nAChRs and PSD-95 to control receptor cluster stability [PMID:22593058]. In mammary epithelium and breast cancer PMCA2 lowers cytosolic calcium to suppress apoptosis, interacts with HER2 in actin-rich domains to maintain HER2-HSP90 stability and signaling, and promotes tumor formation [PMID:20534448, PMID:26729871, PMID:27148852]. Pump specific activity is directly modulated by the cortical cytoskeleton, with F-actin polymerization inhibiting and disruption enhancing Ca2+ extrusion [PMID:28527708].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140657 ATP-dependent activity, GO:0005215 transporter activity, GO:0016787 hydrolase activity
- **localization:** GO:0005886 plasma membrane, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-382551 Transport of small molecules, R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death, R-HSA-112316 Neuronal System
- **partners:** NHERF1, NHERF2, HER2, HSP90, CALCINEURIN, PSD-95, CHRNA7, NPC1
- **complexes:** mGluR1-Homer-IP3R1 signaling complex, PMCA2-NPC1 lysosomal complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | PMCA2 is localized to the stereocilia of inner and outer hair cells, where it actively transports calcium into the endolymph. Mice lacking PMCA2 (dfw2J) have significantly lower endolymph calcium concentrations, establishing that PMCA2 is the primary mechanism for calcium extrusion from stereocilia into endolymph and is required for endolymph calcium maintenance. | PMID:15357414 | Journal of the Association for Research in Otolaryngology : JARO |
| 2006 | High | Differential membrane targeting of PMCA2 in hair cells is determined by alternative splicing: a Leu-Ile motif in 'b'-tail splice variants promotes basolateral sorting, whereas apical targeting of PMCA2 depends on the size of the A-site-spliced insert in the first cytoplasmic loop. | PMID:16803870 | Journal of cell science |
| 2006 | Medium | PMCA2 co-immunoprecipitates with mGluR1, Homer 3, and IP3R1 in cerebellar Purkinje neurons, indicating it is a constituent of the mGluR1 signaling complex. Loss of PMCA2 in null mice results in reduced cerebellar levels of mGluR1, IP3R1, Homer 1b/c, and Homer 3, specifically in Purkinje neurons but not hippocampus, indicating region-specific disruption of metabotropic glutamate receptor signaling. | PMID:17150372 | Molecular and cellular neurosciences |
| 2008 | High | A missense mutation (S877F) in transmembrane domain 6 of PMCA2 (Oblivion allele) does not impair targeting to the plasma membrane but significantly reduces the non-stimulated (basal) calcium-exporting activity of the pump, causing progressive hearing loss with base-to-apex hair cell degeneration. | PMID:18974863 | PLoS genetics |
| 2010 | High | A missense mutation E629K in the second intracellular loop (active site) of PMCA2 (Tommy allele) impairs the long-term, non-stimulated calcium extrusion activity of the pump. Direct measurement by confocal imaging combined with flash photolysis of caged calcium in neonatal utricle sensory epithelium showed impaired calcium export in heterozygous and homozygous Tommy mice, causing profound hearing impairment and progressive hair cell degeneration. | PMID:20826782 | The Journal of biological chemistry |
| 2010 | High | PMCA2 is expressed at the apical surface of mammary epithelial cells during lactation and transports calcium into milk. Loss of PMCA2 expression during mammary gland involution raises intracellular calcium levels and sensitizes mammary epithelial cells to apoptosis. Conversely, overexpression of PMCA2 in T47D breast cancer cells lowers intracellular calcium and protects them from apoptosis. | PMID:20534448 | Proceedings of the National Academy of Sciences of the United States of America |
| 2010 | High | In cerebellar Purkinje neurons, reducing PMCA2 to 50% (heterozygous knockout) nearly doubles the time constant for calcium transient recovery in dendrites, prolongs calcium-dependent K+ currents, weakens climbing fiber responses, and slows action potential firing frequency, demonstrating that PMCA2 is required for the kinetics of calcium clearance that determines Purkinje neuron electrical output and motor coordination precision. | PMID:20083513 | The Journal of physiology |
| 2011 | High | The PMCA2w/a splice variant (expressed in stereocilia) increases its activity only marginally in response to rapid cytoplasmic Ca2+ elevation (unlike other PMCA2 variants that are strongly stimulated), allowing constitutive calcium extrusion in stereocilia. A human mutant (V586M) failed to impair the pump's calcium ejection activity, while a murine mutant displayed evident defects in both basal activity and long-range calcium ejection. | PMID:22047666 | Cell calcium |
| 2012 | Medium | PMCA2 interacts with calcineurin in breast cancer cells (inhibitory interaction). Disruption of the PMCA2/calcineurin interaction activates the calcineurin/NFAT pathway, upregulates the pro-apoptotic protein Fas Ligand, and induces apoptotic cell death; this effect is potentiated when combined with paclitaxel. | PMID:22962307 | Carcinogenesis |
| 2012 | High | PMCA2 is physically associated with α7-nicotinic acetylcholine receptors (α7-nAChRs) and the scaffold protein PSD-95 in hippocampal interneurons. PMCA2 activity limits the duration of calcium elevations produced by α7-nAChR activation. Inhibition of PMCA2 triggers rapid CaMKII- and proteasome-dependent removal of α7-nAChR clusters in a PSD-95-dependent manner, without affecting other calcium-permeable receptors on the same neurons. | PMID:22593058 | The Journal of neuroscience |
| 2012 | High | The w-splice insert in the first intracellular loop of PMCA2 is sufficient to direct apical membrane targeting when inserted into the normally basolateral PMCA4 isoform. Optimizing the PDZ ligand site to interact with scaffolding protein NHERF2 further enhances apical localization of the chimeric pump, demonstrating that the w-insert provides autonomous apical targeting information. | PMID:22252018 | Cell calcium |
| 2016 | High | PMCA2 physically interacts with HER2 in actin-rich membrane domains of breast cancer cells. Knockdown of PMCA2 increases intracellular calcium, disrupts HER2-HSP90 interactions, inhibits HER2 signaling, and causes internalization and degradation of HER2. Knockout of PMCA2 inhibits mammary tumor formation in MMTV-Neu mice, placing PMCA2 upstream of HER2 membrane retention and signaling. | PMID:26729871 | Proceedings of the National Academy of Sciences of the United States of America |
| 2016 | Medium | Silencing of PMCA2 (but not PMCA1 or PMCA4) reduces MDA-MB-231 breast cancer cell proliferation and sensitizes cells to doxorubicin-induced cytotoxicity, demonstrating an isoform-specific role for PMCA2 in breast cancer cell survival. | PMID:27148852 | Scientific reports |
| 2017 | Medium | PMCA2 activity is regulated by the cortical cytoskeleton: disruption of F-actin with cytochalasin D increases PMCA2-mediated Ca2+ extrusion (~50-100%), while stabilization of F-actin with jasplakinolide fully inhibits it. Microtubule disruption with colchicine decreases PMCA activity (~40-60%). These effects occur without changes in surface expression, indicating regulation of specific activity. | PMID:28527708 | Biochimica et biophysica acta. Molecular cell research |
| 2019 | High | NHERF1 interacts with PMCA2 at the apical membrane of lactating mammary epithelial cells and is required for PMCA2's proper apical localization. Loss of NHERF1 in knockout mice displaces PMCA2 from the apical membrane, disrupts apical-basal polarity, and triggers premature Stat3 activation and lysosome-mediated cell death. PMCA2 also interacts with NHERF2, which partially compensates for NHERF1 loss. | PMID:31087002 | Endocrinology |
| 2019 | Medium | PMCA2 expression in the dorsal horn is required for normal nociceptive processing in a sex-specific manner: female (but not male) PMCA2+/- mice show increased mechanical pain sensitivity and reduced heat sensitivity, accompanied by female-specific changes in mGluR1, NMDA receptor subunits, AMPA receptor subunit GluR1, GABA receptor subunits, and glutamate transporter levels in the dorsal horn. | PMID:27702770 | FASEB journal |
| 2019 | Medium | Decreased PMCA2 expression in the dorsal horn parallels increased neuropathic pain in EAE (multiple sclerosis model) and spinal cord injury mice. IL-1β, acting directly on spinal cord neurons in culture, specifically downregulates PMCA2 protein levels (SERCA and NCX remained unaltered), identifying IL-1β as an effector that reduces PMCA2 expression to increase neuronal calcium and pain sensitivity. | PMID:31703709 | Journal of neuroinflammation |
| 2018 | Medium | PMCA2 is required for adequate ERα signaling in the female dorsal horn: ERα agonist induces ERα signaling in PMCA2+/+ but not PMCA2+/- female mice, and estradiol analgesia is lost in PMCA2+/- females. This sex-specific link between PMCA2 and ERα is absent in male mice. | PMID:30467368 | Scientific reports |
| 2013 | Medium | PMCA2 activity is required for Purkinje cell dendritic growth: pharmacological inhibition of PMCA2 with carboxyeosin reduces Purkinje cell dendritic tree size in cerebellar organotypic slice cultures. PMCA2 inhibition also partially rescues dendritic morphology when combined with mGluR1 stimulation, likely via compensatory inactivation of voltage-gated calcium channels. | PMID:24288624 | Neural plasticity |
| 2013 | Medium | Downregulation of PMCA2 in PC12 cells accelerates neuronal differentiation, promotes longer neurite formation, and leads to apoptosis with DNA laddering. PMCA2 suppression triggers compensatory upregulation of PMCA1, PMCA4, and SERCA, and alters voltage-dependent calcium channel expression and contribution to calcium influx. | PMID:22921123 | Cell calcium |
| 2017 | Medium | PMCA2-interacting complex in kidney cells includes 474 proteins identified by immunoprecipitation-mass spectrometry. Functional validation revealed a novel role for PMCA2 as a calcium oxalate monohydrate (COM) crystal-binding protein: neutralization with anti-PMCA2 antibody reduces COM crystal-cell adhesion and crystal internalization, implicating PMCA2 in kidney stone pathogenesis. | PMID:29085954 | Cellular and molecular life sciences : CMLS |
| 2025 | Medium | A splice variant of PMCA2 localizes to the lysosome (not only the plasma membrane) where it forms an evolutionarily conserved complex with NPC1. This lysosomal PMCA2 mediates calcium uptake into lysosomes. Disruption of the NPC1-PMCA2 complex contributes to lysosomal calcium dysregulation in Niemann-Pick disease type C and Parkinson's disease. | PMID:bio_10.1101_2025.10.01.679724 | bioRxiv |
| 2025 | Medium | Cryo-EM structure of human calcium-bound ATP2B2 at 2.64 Å resolution was determined. Structural analysis revealed that neuropsychiatric disease-associated missense variants cluster near the Ca2+ pore and ATP:Mg2+ coordination site. In vitro assays confirmed that missense variants at these structural hotspots impair ATP2B2-mediated Ca2+ extrusion in cellular and biochemical assays. | PMID:bio_10.1101_2025.08.25.672202 | bioRxiv |
| 2023 | Medium | De novo missense ATP2B2 variants (including variants at Ca2+ transport domain residues) cause both loss-of-function and gain-of-function alterations in cytosolic calcium handling in cell-based studies, demonstrating that precise ATP2B2-mediated calcium regulation is required for neurodevelopment and cerebellar function. | PMID:37675773 | Genetics in medicine |

## Citations

- PMID:15357414
- PMID:16803870
- PMID:17150372
- PMID:18974863
- PMID:20083513
- PMID:20534448
- PMID:20826782
- PMID:22047666
- PMID:22252018
- PMID:22593058
- PMID:22921123
- PMID:22962307
- PMID:24288624
- PMID:26729871
- PMID:27148852
- PMID:27702770
- PMID:28527708
- PMID:29085954
- PMID:30467368
- PMID:31087002
- PMID:31703709
- PMID:37675773
- PMID:bio_10.1101_2025.08.25.672202
- PMID:bio_10.1101_2025.10.01.679724
