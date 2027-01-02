# RELN review notes

## 2026-07-14 — source review and annotation adjudication

Deep-research providers were unavailable because of a global quota block, so no provider output was retried or fabricated. This review instead used the local UniProt record, all 88 rows in `RELN-goa.tsv`, the cached publications cited by GOA, and additional cached primary papers needed to resolve the receptor-signaling and protease questions.

### Core biochemical and signaling activity

RELN encodes a secreted extracellular protein. Human loss-of-function evidence describes RELN as a large secreted receptor-binding protein and reports that pathogenic splice variants produce low or undetectable reelin [source: PMID:10973257 "The mutations disrupt splicing of RELN cDNA, resulting in low or undetectable amounts of reelin protein."] [source: PMID:10973257 "RELN encodes a large (388 kD) secreted protein that acts on migrating cortical neurons by binding to the very low density lipoprotein receptor (VLDLR), the apolipoprotein E receptor 2 (ApoER2; refs 9-11 ), alpha3beta1 integrin and protocadherins."]

Direct biochemical evidence establishes binding to the canonical lipoprotein-family receptors [source: PMID:10571240 "Here, we demonstrate that Reelin binds directly to lipoprotein receptors, preferably the very low-density lipoprotein receptor (VLDLR) and apolipoprotein E receptor 2 (ApoER2)."] Receptor dependence of the downstream DAB1 response is supported by loss-of-receptor experiments [source: PMID:12670700 "These findings demonstrate that ApoER2 and VLDLR are essential for Reelin signaling and that no other receptor molecules can compensate for their role in mediating tyrosine phosphorylation of Dab1."]

Functional reelin is multimeric. The cached abstract identifies Cys2101 as linking the minimum covalent homodimer [source: PMID:21844191 "Detailed analysis of tryptic fragments produced from the purified reelin proteins revealed that the minimum unit of the multimer is a homodimeric reelin linked via Cys(2101) present in the central region"] and reports that disrupting this disulfide linkage preserves receptor binding but impairs signaling. The core function was therefore represented as lipoprotein-particle-receptor binding in the reelin-mediated signaling pathway, active in extracellular matrix and as part of the reelin complex.

### Separation of activity from biological outcomes

Neuronal migration, brain lamination, neuronal differentiation, synaptic maturation, plasticity, learning, and behavior are supported consequences of reelin signaling, but they are not additional autonomous molecular activities. The review therefore keeps these annotations as non-core outcomes while retaining receptor binding, receptor-ligand activity, reelin-mediated signaling, extracellular localization, and reelin-complex membership as core assertions. The review article used for many orthology transfers explicitly describes both developmental and adult contexts [source: PMID:28887403 "Reelin is a large extracellular matrix protein with relevant roles in mammalian central nervous system including neurogenesis, neuronal polarization and migration during development; and synaptic plasticity with its implications in learning and memory, in the adult."]

### Protease activity is disputed

The two serine-type-peptidase annotations were left `UNDECIDED`. An early study reported intrinsic activity [source: PMID:11689558 "Here we show that reelin is a serine protease and that proteolytic activity is relevant to its function"], whereas a later direct re-evaluation found no laminin degradation and concluded the opposite [source: PMID:20522975 "It is thus likely that Reelin is not a serine protease and is unable to degrade extracellular matrix."] The latter does not by itself prove that no substrate or condition can reveal proteolysis, so neither confident acceptance nor confident removal is warranted. Protease activity is excluded from the synthesized core function pending independent resolution.

### Cerebellar top-down decomposition context

PMID:20809939 was read in full because it anchors RELN in the slide-driven cerebellar hierarchy. Its conclusion is deliberately narrow: the observed mechanism concerns a subset of early/posterior-born Purkinje cells in mouse lateral cerebellum [source: PMID:20809939 "Previously unknown behaviors are revealed for a subset of Purkinje cells born early in the posteior lateral cerebellum: tangential migration; early axonogenesis; and Reelin-dependent reorientation initiating PP formation."] The paper supports a Reelin-dependent reorientation/posture-change step that initiates Purkinje-plate formation in that cohort. It does not establish that every Purkinje-cell cohort uses the identical mechanism, and it is not direct human evidence. This outcome is recorded as cerebellar context and a knowledge gap rather than folded into the project-independent core molecular activity.

### Annotation decisions

The 88 source rows comprise 20 `ACCEPT`, 56 `KEEP_AS_NON_CORE`, 2 `MARK_AS_OVER_ANNOTATED`, 10 `UNDECIDED` dispositions. A separate new inference on integrin activation uses the mouse experiment by Sekine et al.

No GOA row was deleted, merged, or reordered; duplicate evidence rows were preserved. No isoform-specific or negated annotations were present in the seeded set.

## 2026-12-20 · Mouse evidence behind the human small-GTPase ISS

Ballif et al. measured the Rap1 response in Reelin-stimulated neurons [source: PMID:15062102 "We report that Reelin stimulates tyrosine phosphorylation of C3G and activates Rap1."]. Sekine et al. identified the specific integrin output [source: PMID:23083738 "after Reelin binds to its receptors, it activates integrin α5β1 through the intracellular Dab1-Crk/CrkL-C3G-Rap1 pathway"]. The human ISS names mouse Q60841.

The mouse Rap1 IDA cites Ballif et al. directly. Mouse TOR and PI3K/Akt IDAs cite PMID:21664258, and the MGI dendrite IDA cites PMID:15677725. Each human source row cites its transfer method. [Mouse GO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q60841&goId=GO%3A0051057%2CGO%3A0051897%2CGO%3A0032008%2CGO%3A0030425&goUsage=exact)

Umemura et al. stained mouse olfactory bulb projection neurons with anti-Reelin and examined dendrite orientation in wild-type tissue (Figure S5C) [PMID:25704077; quoted from the paper, not in our copy: The Reelin-positive dendrites of mitral cells are oriented in an apical direction]. [Primary study, results and Figure S5](https://doi.org/10.1080/09168451.2015.1012042)

## 2026-12-26 · Rap1 and migration direction

- The mouse donor IDA for GO:0051057 reports the switch response. [source: PMID:15062102 "We report that Reelin stimulates tyrosine phosphorylation of C3G and activates Rap1."]
- Jossin and Cooper identified the output in developing mouse cortex. [source: PMID:21516100 "Projection neurons migrate from the ventricular zone to the neocortical plate during the development of the mouse brain."] [source: PMID:21516100 "Here we show that Reelin, the Rap1 GTPase and N-cadherin (NCad) are important for multipolar neurons to polarize their migration toward the cortical plate."] Active Rap1 supplied a partial rescue downstream of Reelin receptor inhibition. [source: PMID:21516100 "To test the relationship between Reelin, Rap1 and NCad in MMZ neurons, we first tested whether we could rescue MMZ neurons with blocked Reelin receptors by expressing active Rap1A63E. Indeed, Rap1A63E partly rescued radial migration by Reelin-inhibited cells (Fig. 5f,g)."]
- The human RELN-del experiment tests migration direction in a different neuron population. [source: PMID:30022058 "In this study, we generated human-induced pluripotent stem cells carrying a rare RELN variant (RELN-del) using targeted genome editing; cells were further differentiated into highly homogeneous dopaminergic neurons."] [source: PMID:30022058 "Single-cell trajectory analysis revealed that control neurons possessed directional migration even in vitro, while RELN-del neurons demonstrated a wandering type of migration."] Whether these human neurons use the same Rap1 mechanism remains open.
- Sekine et al. independently connected Reelin to α5β1 activation and terminal translocation. [source: PMID:23083738 "Here, we show that after Reelin binds to its receptors, it activates integrin α5β1 through the intracellular Dab1-Crk/CrkL-C3G-Rap1 pathway."] [source: PMID:23083738 "This intracellular pathway is required for terminal translocation and the activation of Reelin signaling promotes neuronal adhesion to fibronectin through integrin α5β1."]

The generic ISS row is now marked over-annotated. GO:0038026 preserves the named pathway, GO:2001222 records regulation of neuron migration, and the existing mouse-to-human inference for integrin activation retains its own reference.
