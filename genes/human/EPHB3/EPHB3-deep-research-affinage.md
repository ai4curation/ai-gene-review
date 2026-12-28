---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EPHB3
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: P54753
self_evaluation_pairwise: win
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

# Affinage mechanistic annotation for EPHB3 (human)

## Current model (mechanistic narrative)

EphB3 is an ephrin-B-family receptor tyrosine kinase that converts ephrinB3 engagement into bidirectional control of cell adhesion, migration, proliferation, and survival across epithelial, neural, and skeletal tissues [PMID:15536074, PMID:20496368, PMID:24810043]. Upon ligand binding it autophosphorylates in trans at juxtamembrane tyrosines, with Tyr-614 serving as the principal docking site that recruits the SH2 adaptors rasGAP, Crk, and Fyn, while its C-terminal PDZ motif binds the Ras effector AF6 in a kinase-dependent manner [PMID:9674711, PMID:9707552, PMID:27478969]. Active EphB3 nucleates downstream signaling complexes—assembling a RACK1–PP2A–Akt module that dampens Akt phosphorylation and migration in lung cancer [PMID:22314363], and rebalancing Rho-family GTPases by lowering Rac1/Cdc42 and raising RhoA to inhibit directional migration; this migratory restraint is kinase-independent whereas inhibition of integrin adhesion requires kinase activity [PMID:15536074]. In epithelia EphB3 drives a mesenchymal-to-epithelial transition with restored E-cadherin and cell–cell adhesion and suppressed tumor growth, consistent with a role in intestinal compartmentalization that is set by Mule-dependent degradation of EphB3 protein [PMID:19483190, PMID:27184401]. In the absence of ephrinB3, EphB3 behaves as a dependence receptor: it is cleaved by initiator caspases via the adaptor Dral/FHL-2 to trigger apoptosis in neurons, oligodendrocytes, and endothelial cells, and ligand binding blocks this death program—a mechanism conserved in human injury tissue [PMID:24810043, PMID:33305261, PMID:29311672]. EphB3 also restrains neural stem/progenitor proliferation through p53 [PMID:20496368], and astrocytic EphB3 controls synaptic d-serine availability and NMDAR-dependent plasticity and memory [PMID:40081519]. EPHB3 expression is tightly controlled transcriptionally—activated by an ASCL2/Wnt/Notch enhancer and silenced by SNAIL1-directed recruitment of LSD1/HDAC corepressors and by TCF7L1—and post-transcriptionally by YTHDF2-mediated m6A decay of its mRNA [PMID:24707046, PMID:25277775, PMID:27333864, PMID:35582627].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0140096 catalytic activity, acting on a protein, GO:0016740 transferase activity, GO:0060089 molecular transducer activity, GO:0001618 virus receptor activity
- **localization:** GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-5357801 Programmed Cell Death, R-HSA-1266738 Developmental Biology, R-HSA-74160 Gene expression (Transcription)
- **partners:** EFNB3, AF6, RASA1, CRK, FYN, RACK1, FHL2, EGFR
- **complexes:** RACK1-PP2A-Akt complex, EphB3-FHL-2/Dral-caspase death complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | EphB3 (HEK2) interacts via its C-terminal PDZ-binding motif with the PDZ domain of the Ras-binding protein AF6; this interaction with full-length AF6 (but not the isolated PDZ domain) depends on EphB3 kinase activity. Endogenous AF6 is phosphorylated by EphB3 and EphB2 in a ligand-dependent fashion in NIH 3T3 and NG108 cells. | PMID:9707552 | Proceedings of the National Academy of Sciences of the United States of America |
| 1998 | High | Tyrosine-614 (Y614) is the major autophosphorylation site of EphB3 (HEK2) and functions as a multi-docking site for SH2-domain-containing proteins rasGAP (via its N-terminal SH2 domain), Crk, and Fyn; a Y614F substitution abolishes binding of all three. | PMID:9674711 | Oncogene |
| 1998 | Medium | Ephrin-B3 is a high-affinity ligand for EphB3 (Kd ~1 nM) with selectivity among the transmembrane ephrin-B family; it is expressed at the dorsal and ventral midline of the neural tube (floor plate). | PMID:9484836 | Oncogene |
| 2002 | Medium | Human RYK associates with EphB2 and EphB3, requiring both extracellular and cytoplasmic domains of RYK; this association is not dependent on Eph receptor activation. Unlike murine Ryk, human RYK is not phosphorylated by EphB3. | PMID:11956217 | The Journal of biological chemistry |
| 2004 | High | EphB3 kinase activity is required for inhibition of integrin-mediated cell adhesion and induction of cell rounding, but directional cell migration inhibition is kinase-independent. Both wild-type and kinase-dead EphB3 reduce Rac1 and Cdc42 activity upon ephrin-B1 stimulation, with a relative increase in RhoA signaling mediating migration inhibition. | PMID:15536074 | The Journal of biological chemistry |
| 2006 | High | EphB3 expressed by recruited macrophages at the optic nerve injury site supports adult retinal ganglion cell (RGC) axon re-extension and sprouting after injury; loss of EphB3 greatly decreases axon plasticity without affecting intrinsic axon growth potential. Injured RGC axons express EphrinB3 and bind recombinant EphB3 protein in vivo. | PMID:16554460 | The Journal of neuroscience |
| 2009 | Medium | EphB3 overexpression in HT-29 colorectal cancer cells promotes mesenchymal-to-epithelial transition (MET): reorganizes cortical actin, increases E-cadherin/ZO-1/plakoglobin, decreases fibronectin and nuclear β-catenin, inactivates CrkL-Rac1, increases Ca2+-dependent cell-cell adhesion, and suppresses tumor growth in xenografts. | PMID:19483190 | Carcinogenesis |
| 2010 | High | EphB3 signaling suppresses neural stem/progenitor cell (NSPC) proliferation in the subventricular zone in a p53-dependent manner. EphB3 activation by ephrinB3-Fc increases p53 expression; pharmacological inhibition or siRNA knockdown of p53 attenuates ephrinB3-Fc-mediated growth suppression. In the absence of ligand, EphB3 induces cell death. | PMID:20496368 | Stem cells |
| 2011 | Medium | In NSCLC cells, EphB3 promotes cell growth and migration in a kinase-independent manner when overexpressed; silencing EphB3 reduces DNA synthesis, activates caspase-8-mediated apoptosis, and increases focal adhesion accumulation to suppress migration. | PMID:21266352 | Cancer research |
| 2012 | High | Kinase-activated EphB3 in NSCLC assembles a ternary signaling complex comprising RACK1, PP2A, and Akt, leading to reduced Akt phosphorylation and inhibition of cell migration. RACK1 mediates assembly of this complex in response to EphB3 activation. | PMID:22314363 | Nature communications |
| 2012 | High | EphB2 and EphB3 forward signaling (not reverse signaling) are required for palatal mesenchyme proliferation and palate development; foetuses with cytoplasmic-truncated EphB2 (capable of reverse but not forward signaling) plus EphB3-null develop cleft palate due to reduced palatal shelf proliferation. | PMID:19032981 | Mechanisms of development |
| 2014 | High | SNAIL1 silences EPHB3 by competitively displacing the stem cell factor ASCL2 from an E-box motif in the EPHB3 promoter/enhancer, then recruiting corepressor complexes containing HDACs and the histone demethylase LSD1, collapsing active chromatin. SNAIL2, but not ZEB1, also represses EPHB3 reporter constructs. | PMID:25277775 | Molecular oncology |
| 2014 | High | A transcriptional enhancer at the EPHB3 locus integrates input from ASCL2, Wnt/β-catenin, MAP kinase, and Notch signaling; low Notch activity causes enhancer decommissioning and EPHB3 silencing in colorectal carcinoma. Restoring Notch activity re-establishes enhancer function and EPHB3 expression. | PMID:24707046 | Proceedings of the National Academy of Sciences of the United States of America |
| 2014 | High | EphB3 functions as a dependence receptor in neurons: in the absence of ephrinB3 ligand, EphB3 is cleaved by caspases and induces cell death; ephrinB3 stimulation blocks this cleavage and prevents apoptosis. Infusion of clustered ephrinB3-Fc reduces cortical infarct and cell death after controlled cortical impact injury via EphB3-dependent mechanism. | PMID:24810043 | Cell death & disease |
| 2015 | High | EphB3 mediates oligodendrocyte cell death in the injured spinal cord through a dependence receptor mechanism; ephrinB3 ligand administration promotes oligodendrocyte survival both in vivo and in vitro under pro-apoptotic conditions. Genetic ablation of EphB3 increases myelin basic protein expression and improves locomotor function after SCI. | PMID:26469970 | Cell death & disease |
| 2016 | Medium | TCF7L1 represses EPHB3 expression in colorectal cancer cells; loss of TCF7L1 activates EPHB3 as a CTNNB1/TCF target gene. Knockdown of EPHB3 partially restores growth and normal cell cycle progression in TCF7L1-null CRC cells. | PMID:27333864 | Scientific reports |
| 2016 | Medium | EphB3 stimulates migration and metastasis in papillary thyroid cancer in a kinase-dependent manner through activation of Vav2, a Rho GEF, leading to increased Rac1 activity and decreased RhoA activity. EphB3 knockdown suppresses Vav2 and reverses this GTPase balance. | PMID:27986811 | The Journal of biological chemistry |
| 2016 | Medium | The Mule E3 ubiquitin ligase targets EphB3 for proteasomal and lysosomal degradation in the intestinal stem cell niche, controlling EphB3 protein levels and thus crypt-villus cell positioning. | PMID:27184401 | Cell stem cell |
| 2016 | High | EphB3 receptors in the juxtamembrane region undergo autophosphorylation in trans (not in cis), demonstrated using isoform-specific covalent inhibitors; a unique cysteine in the EphB3 hinge region (absent in other human kinases) allows covalent inhibitor targeting. Co-crystal structures confirmed covalent linkage between EphB3 and quinazoline inhibitors. | PMID:27478969 | Journal of the American Chemical Society |
| 2016 | Medium | EphB3 signaling in the hippocampus after traumatic brain injury promotes synaptic loss and reduces d-serine levels; EphB3-/- mice show preserved long-term potentiation, improved hippocampal-dependent learning, and attenuated synapse loss and d-serine reduction compared to wild-type injured mice. | PMID:27317833 | Neurobiology of disease |
| 2018 | Medium | EphB3 functions as a pro-apoptotic dependence receptor in cortical endothelial cells after TBI; in the absence of EphB3, endothelial cell survival is increased, blood-brain barrier permeability is reduced, and astrocyte-EC membrane interactions are enhanced after controlled cortical impact. | PMID:29311672 | Cell death & disease |
| 2018 | Medium | EphB3 suppresses glioma invasion, migration, and proliferation by downregulating the EGFR-PI3K/AKT signaling pathway; EphB3 knockdown upregulates EGFR, p-PI3K, and p-AKT, while overexpression downregulates these proteins. | PMID:38341169 | Brain research |
| 2019 | Medium | In cetuximab-resistant colorectal cancer, EGFR and EphB3 physically interact (co-immunoprecipitation), and this binding increases upon resistance acquisition, leading to STAT3 activation; inhibition of EphB3 decreases STAT3 activity. | PMID:31149041 | Theranostics |
| 2020 | High | EphB3 interacts with initiator caspases (caspase-8 or caspase-9) and the adaptor protein Dral/FHL-2 to mediate its cleavage and activate dependence receptor cell death in oligodendrocytes after brain injury; blocking this pathway with ephrinB3-Fc improves oligodendrocyte survival, myelin sparing, axonal conductance, and behavioral recovery in mice and conserved mechanism found in human TBI patients. | PMID:33305261 | Brain communications |
| 2022 | Medium | YTHDF2 binds to m6A sites in the 3'UTR of EPHB3 mRNA to decrease its stability and reduce EPHB3 protein levels, thereby activating the PI3K/Akt and NF-κB signaling pathways and promoting temozolomide resistance in glioblastoma. | PMID:35582627 | Clinical & translational immunology |
| 2024 | Medium | EphB3 acts as a negative regulator of osteogenic differentiation in mesenchymal stromal/stem cells; absence of EphB3 signaling reduces expression of BMP pathway inhibitors, increases Bmp7 expression, increases osteoprogenitor and preosteoblast proportions, and reduces osteoclast numbers, preventing bone loss in ovariectomy and glucocorticoid-induced osteoporosis mouse models. | PMID:38739682 | Journal of bone and mineral research |
| 2025 | High | Astrocytic EphB3 receptors regulate synaptic d-serine availability at CA3-CA1 hippocampal synapses: stimulation of EphB3 with exogenous ephrinB3 increases d-serine and NMDAR activity, while inhibition of endogenous EphB3 impairs NMDAR-dependent LTP. Astrocyte-specific knockdown of EphB3 causes hippocampal plasticity deficits and novel object recognition memory impairment that can be rescued by exogenous d-serine. | PMID:40081519 | Progress in neurobiology |
| 2025 | Medium | MHV68 gH/gL glycoprotein complex directly interacts with EphB3 (and EphA4), enabling viral entry; ectopic expression of EphB3 enables MHV68 infection of otherwise non-permissive human B cells, demonstrating EphB3 functions as an entry receptor for this gammaherpesvirus. | PMID:bio_10.1101_2025.06.05.657996 | bioRxiv |

## Citations

- PMID:11956217
- PMID:15536074
- PMID:16554460
- PMID:19032981
- PMID:19483190
- PMID:20496368
- PMID:21266352
- PMID:22314363
- PMID:24707046
- PMID:24810043
- PMID:25277775
- PMID:26469970
- PMID:27184401
- PMID:27317833
- PMID:27333864
- PMID:27478969
- PMID:27986811
- PMID:29311672
- PMID:31149041
- PMID:33305261
- PMID:35582627
- PMID:38341169
- PMID:38739682
- PMID:40081519
- PMID:9484836
- PMID:9674711
- PMID:9707552
- PMID:bio_10.1101_2025.06.05.657996
