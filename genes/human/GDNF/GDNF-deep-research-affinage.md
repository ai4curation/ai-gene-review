---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/GDNF
affinage_run_date: 2026-06-10T01:55:21
uniprot_accession: P39905
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 23
citation_count: 24
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for GDNF (human)

## Current model (mechanistic narrative)

GDNF is a secreted neurotrophic factor that orchestrates neuronal survival, epithelial branching morphogenesis, and stem cell maintenance by engaging a multicomponent receptor system in which it binds with high affinity to the GPI-anchored co-receptor GFRα1, and this complex then recruits and induces tyrosine phosphorylation of the RET receptor tyrosine kinase as the signaling component [PMID:8657309, PMID:8657282, PMID:8657281]. RET activation requires recruitment into lipid rafts together with Src, and drives downstream MAPK, PI3K, and CREB outputs [PMID:11106404]. In vivo, GDNF is essential for development of the enteric nervous system, kidneys, and multiple peripheral neuron populations [PMID:8657308]. In RET-expressing epithelia, GDNF functions as a chemoattractant that reorganizes the actin cytoskeleton and directs migration [PMID:9732293], and during kidney development GDNF/RET signaling shapes ureteric bud branching through PI3K/PTEN-regulated chemotaxis [PMID:17540362] and through induction of the ETS transcription factors Etv4 and Etv5, which control downstream targets including Cxcr4, Myb, Met, and Mmp14 [PMID:19898483]. GDNF also signals independently of RET: via GFRα1 it activates Src-family kinases and, in complex with NCAM, activates Fyn and FAK [PMID:10601639, PMID:12953054], while GDNF-bound GFRα1 mediates trans-homophilic adhesion that drives presynaptic differentiation in hippocampal neurons and supports adult-born granule cell dendritic maturation through CREB [PMID:17310246, PMID:31875542]. In hepatic stellate cells GDNF binds directly to ALK5 to activate Smad2/3 signaling independently of GFRα1, promoting fibrosis [PMID:31171625]. GDNF maintains spermatogonial stem cell self-renewal by blocking differentiation through selective AKT3 phosphorylation, with peritubular myoid and Sertoli cells serving as cyclically and hormonally regulated sources [PMID:26831079, PMID:29440301, PMID:28051360]. The SorLA sorting receptor controls GDNF turnover by routing the GDNF/GFRα1 complex to endosomes, targeting GDNF for lysosomal degradation while recycling GFRα1 and routing RET to endosomes [PMID:23333276].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0048018 receptor ligand activity, GO:0098631 cell adhesion mediator activity, GO:0098772 molecular function regulator activity
- **localization:** GO:0005576 extracellular region, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-1266738 Developmental Biology, R-HSA-1474165 Reproduction, R-HSA-5357801 Programmed Cell Death, R-HSA-9609507 Protein localization
- **partners:** GFRA1, RET, GFRA2, NCAM1, ALK5, SORL1, SRC
- **complexes:** GDNF/GFRα1/RET receptor complex, GDNF/GFRα1/NCAM complex

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1996 | High | GDNF signals through a multicomponent receptor system: it binds with high affinity to a novel GPI-linked protein (GDNFR-alpha/GFRα1), and this complex then promotes physical association with and tyrosine phosphorylation of the orphan receptor tyrosine kinase RET, making GFRα1 the ligand-binding component and RET the signaling component. | PMID:8657309, PMID:8657282, PMID:8657281 | Nature |
| 1996 | High | RET is a functional receptor for GDNF: GDNF binds to and induces tyrosine phosphorylation of the RET proto-oncogene product in motor neuron cell lines; transfection of RET into naive fibroblasts confers GDNF-binding ability and mediates survival/growth responses to GDNF. | PMID:8657281, PMID:8657282 | Nature |
| 1996 | High | GDNF-deficient mice completely lack the enteric nervous system, ureters, and kidneys, and have deficits in dorsal root ganglion, sympathetic, and nodose neurons, establishing that GDNF is essential in vivo for development/survival of enteric neurons and the renal system. | PMID:8657308 | Nature |
| 1997 | High | A second GPI-linked co-receptor, TrnR2 (GFRα2), can mediate both neurturin and GDNF signaling through RET in vitro, but shows ~30-fold higher sensitivity to neurturin than GDNF, while TrnR1 (GFRα1)-expressing cells respond equivalently to both factors, indicating distinct ligand preferences among GFRα co-receptors. | PMID:9182803 | Neuron |
| 1999 | Medium | GDNF can activate Src-family tyrosine kinase(s) via GPI-linked GFRα1 independently of RET, subsequently triggering phosphorylation of MAPK, CREB, and PLCγ in RET-deficient neurons and cell lines. | PMID:10601639 | FEBS letters |
| 2000 | Medium | GFRα1 is localized to lipid rafts in the plasma membrane; GDNF binding to GFRα1 recruits RET to lipid rafts and triggers association with Src, which is required for effective downstream signaling leading to differentiation and neuronal survival. | PMID:11106404 | European journal of biochemistry |
| 2003 | Medium | GDNF can signal through GFRα1 in a RET-independent manner: in cells lacking RET, GDNF binds with high affinity to a complex of NCAM and GFRα1, activating Fyn and FAK kinases. | PMID:12953054 | Journal of cell science |
| 2003 | High | GDNF-deprived sympathetic neurons die via a novel non-mitochondrial caspase-dependent pathway that requires MLK kinases, c-Jun phosphorylation (at Ser73 but not Ser63), and caspase-2 and -7, but does not involve cytochrome c release, Bax, caspase-9, or Bcl-xL—distinct from the NGF-deprivation death pathway. | PMID:14657232 | The Journal of cell biology |
| 1998 | High | Activation of the RET pathway by GDNF in MDCK renal epithelial cells results in increased cell motility, dissociation of cell-cell adhesion, formation of lamellipodia and filopodia, actin cytoskeleton reorganization, and directed migration toward a localized GDNF source, demonstrating that GDNF acts as a chemoattractant for RET-expressing epithelial cells. | PMID:9732293 | The Journal of cell biology |
| 2007 | High | GDNF triggers trans-homophilic binding between GFRα1 molecules on opposing cell surfaces, mediating ligand-induced cell adhesion (LICAM); in the presence of GDNF, GFRα1 induces localized presynaptic differentiation in hippocampal neurons (clustering of vesicular proteins, neurotransmitter transporters, and activity-dependent vesicle recycling); Gdnf mutant mice show reduced synaptic localization of presynaptic proteins and decreased density of presynaptic puncta. | PMID:17310246 | Nature neuroscience |
| 2009 | High | ETS transcription factors Etv4 and Etv5 are positively regulated downstream of GDNF/RET signaling in ureteric bud tips; double knockout of Etv4/Etv5 causes renal agenesis or severe hypodysplasia; downstream targets of this pathway include Cxcr4, Myb, Met, and Mmp14, placing Etv4/Etv5 as key nodes in the GDNF→RET→branching morphogenesis pathway. | PMID:19898483 | Nature genetics |
| 2007 | High | PTEN suppresses RET-mediated cell migration and chemotaxis downstream of GDNF; RET activation results in asymmetric localization of phosphatidylinositol triphosphates; conditional loss of PTEN alters the pattern of ureteric bud branching morphogenesis in developing mouse kidneys, demonstrating that the PI3K/PTEN axis shapes epithelial branching in response to GDNF/RET. | PMID:17540362 | Developmental biology |
| 2013 | High | SorLA acts as a sorting receptor for the GDNF/GFRα1 complex, directing it from the cell surface to endosomes; through this mechanism GDNF is targeted to lysosomes for degradation while GFRα1 recycles; SorLA/GFRα1 complex also targets RET for endocytosis (but not degradation); SorLA-deficient mice have elevated GDNF levels, altered dopaminergic function, marked hyperactivity, and reduced anxiety. | PMID:23333276 | Cell reports |
| 2015 | High | Parkin and RET/GDNF signaling exhibit genetic crosstalk in protecting dopaminergic neurons: double parkin/RET knockout mice show accelerated dopaminergic cell loss compared to single knockouts; GDNF stimulation rescues mitochondrial defects in parkin-deficient cells via RET-PI3K-NF-κB pathway activation; parkin expression restores mitochondrial function in GDNF/RET-deficient cells through the same NF-κB pathway. | PMID:25822020 | The Journal of clinical investigation |
| 2016 | High | Peritubular myoid (PM) cells are an essential source of GDNF for spermatogonial stem cell (SSC) development in vivo: conditional knockout of Gdnf specifically in PM cells causes infertility due to collapse of spermatogenesis and loss of undifferentiated spermatogonia, and testosterone induces GDNF expression in PM cells. | PMID:26831079 | Proceedings of the National Academy of Sciences of the United States of America |
| 2018 | High | GDNF is expressed cyclically during spermatogenesis; stage-specific ectopic GDNF expression causes accumulation of GFRA1+ SSCs; GDNF promotes SSC self-renewal by blocking differentiation rather than promoting proliferation; increased GDNF signaling leads to selective phosphorylation of AKT3 (not AKT1 or AKT2) in undifferentiated spermatogonia, independent of RPS6 phosphorylation. | PMID:29440301 | Development (Cambridge, England) |
| 2019 | High | GDNF promotes hepatic stellate cell (HSC) activation and liver fibrosis through ALK5 (at residues His39 and Asp76) and downstream Smad2/3 signaling, independently of GFRα1; this was demonstrated by surface plasmon resonance, molecular docking, mutagenesis and co-immunoprecipitation confirming direct GDNF-ALK5 binding. | PMID:31171625 | Gut |
| 2019 | High | GDNF acting through GFRα1 controls dendritic structure and spine density of adult-born granule cells in the hippocampus; conditional GFRα1 mutant mice show deficits in behavioral pattern separation; running increases GDNF in the dentate gyrus and promotes GFRα1-dependent CREB activation and dendrite maturation. | PMID:31875542 | Cell reports |
| 2017 | High | NOTCH signaling in Sertoli cells downregulates GDNF expression: the NOTCH targets HES1 and HEY1 (transcriptional repressors) directly bind the Gdnf promoter to suppress GDNF transcription, antagonizing FSH/cAMP-driven GDNF expression; spermatogonial progenitors activate this negative feedback via JAG1 on their surface. | PMID:28051360 | Stem cells and development |
| 2019 | Medium | GDNF/Ret signaling is required for muscle stem cell (MuSC) quiescence and self-renewal; Gas1 reduces Ret signaling and thereby suppresses MuSC self-renewal capacity; exogenous GDNF counteracts Gas1 by stimulating Ret signaling and enhancing MuSC self-renewal and regeneration. | PMID:32021964 | Nature metabolism |
| 2020 | Medium | In glioblastoma cells, pCREB-induced crosstalk between DNA hypermethylation at CRE in GDNF silencer II and histone H3 acetylation at GDNF enhancer II drives high GDNF transcription: hypermethylation at silencer II reduces pCREB binding there, increasing pCREB binding to enhancer II, which recruits CBP (histone acetyltransferase), increasing H3 acetylation and RNA Pol II recruitment at the TSS. | PMID:32183903 | Clinical epigenetics |
| 2021 | Medium | Enteric glial cells (EGCs) produce GDNF in vivo and in vitro; EGC-derived GDNF is required for intestinal epithelial barrier (IEB) maturation and protection from TNFα-induced barrier disruption, acting through the RET receptor on epithelial cells; GDNF depletion from EGC supernatants or RET receptor blockade abrogates EGC-mediated barrier protection. | PMID:33672854 | International journal of molecular sciences |
| 2021 | Medium | GDNF and neurturin acutely and differentially regulate activity of approximately 50% of myenteric neurons, with distinct effects on smooth muscle contractions, as revealed by differential expression of Gfra1 and Gfra2 in neuronal subtypes identified by single-cell RNA-seq. | PMID:33444816 | Cellular and molecular gastroenterology and hepatology |

## Citations

- PMID:10601639
- PMID:11106404
- PMID:12953054
- PMID:14657232
- PMID:17310246
- PMID:17540362
- PMID:19898483
- PMID:23333276
- PMID:25822020
- PMID:26831079
- PMID:28051360
- PMID:29440301
- PMID:31171625
- PMID:31875542
- PMID:32021964
- PMID:32183903
- PMID:33444816
- PMID:33672854
- PMID:8657281
- PMID:8657282
- PMID:8657308
- PMID:8657309
- PMID:9182803
- PMID:9732293
