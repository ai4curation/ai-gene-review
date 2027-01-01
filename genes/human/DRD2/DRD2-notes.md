# DRD2 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `DRD2-uniprot.txt` (P14416): function, activity regulation, subunit, subcellular location, PTM, isoforms.
- Cached publications, full text: PMID:17380124, PMID:20531939, PMID:21645528, PMID:22888021, PMID:23373701,
  PMID:23637801, PMID:26554819, PMID:28154160, PMID:32103023, PMID:32493513, PMID:32528175, PMID:33353947,
  PMID:33571431.
- Cached publications, abstract only: PMID:8301582, PMID:8413587, PMID:8666994, PMID:10692483, PMID:16839358,
  PMID:17194762, PMID:18668123, PMID:21711983, PMID:23493394, PMID:23624386, PMID:26535572, PMID:28734930,
  PMID:37221270.
- PubMed abstracts read (not cached, cited in `reason` text only, not in `supported_by`):
  - search "Baik 1995 parkinsonian-like locomotor impairment mice lacking dopamine D2 receptors" -> PMID:7566118
    (D2-deficient mice akinetic and bradykinetic).
  - search "Maldonado 1997 absence of opiate rewarding effects mice lacking dopamine D2 receptors" -> PMID:9252189
    (no morphine place preference in D2-/- mice; withdrawal unchanged).
  - search "opsin 5 dopamine pathway light-dependent vascular development eye hyaloid" -> PMID:30936473 (dopamine
    acts directly on hyaloid endothelium to suppress VEGFR2; the abstract does not name the receptor subtype).
- QuickGO used for term definitions (GO:0097648, GO:0032795, GO:0001965, GO:0042417, GO:0051584, GO:0160213,
  GO:1900168) and to check ancestry behind the TOO_GENERAL rows (GO:0048148 under GO:0042220; GO:0048149 under
  GO:0045471 and GO:0097305; GO:0001659 under GO:0042592; GO:0050709 under GO:1903530; GO:2000987 under GO:0051240).

Key findings:
- Core: Gi/Go-coupled dopamine receptor at the plasma membrane; agonist-bound DRD2-Gi structures [source: PMID:32528175 "leading to stimulation of Gi and inhibition of adenylyl cyclase"] (PMID:33571431) and cAMP inhibition in HEK293
  cells [source: PMID:8666994 "D2 receptors inhibit prostaglandin E1-stimulated cyclic AMP levels by >90%"] (PMID:26554819).
- Surface expression needs C443 palmitoylation; the Golgi rows rest on a palmitoylation-deficient mutant that is
  retained in the Golgi [PMID:26535572], so they are marked over-annotated (transit/mutant retention, not residence).
- Primary cilium location real but non-core [PMID:20531939; PMID:28154160 short isoform only].
- DRD2 binds DAT and promotes its surface delivery and dopamine uptake [PMID:17380124]; used to keep the dopamine
  uptake regulation rows (IC, ISS, IEA) as non-core.
- Homo-oligomers documented [PMID:18668123, PMID:23637801, PMID:28734930]; identical protein binding kept non-core.

Decisions worth a second look:
- Rodent transfer rows: mouse ISS rows (mostly knockout phenotypes) kept as non-core, following DRD4; rat Ensembl
  Compara "response to <agent>" rows (hypoxia, iron, toxic substance, xenobiotic, estradiol, retinoic acid, nicotine,
  inactivity, axon injury, cellular response to ethanol) marked over-annotated as likely expression/pharmacology
  responses. Parents of kept drug-behaviour rows (response to cocaine, response to ethanol, response to alcohol)
  marked TOO_GENERAL. Rat development rows (striatum, orbitofrontal cortex, forebrain), synapse assembly, Wnt,
  autophagy, sperm/acrosome and synaptic vesicle locations marked over-annotated; none of the rat sources were read.
- GO:0042417 dopamine metabolic process (IC from receptor activity, PMID:8301582) REMOVE: receptor binding is not
  metabolism.
- GO:0050482 arachidonate secretion (IDA, PMID:8301582) UNDECIDED: abstract-only, D2 result not visible; candidate
  replacement GO:0090238 positive regulation of arachidonate secretion (as DRD4).
- GO:0032467 positive regulation of cytokinesis (IMP, PMID:22888021) marked over-annotated: single RNAi screen hit,
  DRD2 near the detection limit (Ct ~37) in the screened cells.
- GO:0060079 excitatory postsynaptic potential (NAS, review PMID:21711983) marked over-annotated.
- GO:0060158 PLC-activating dopamine signalling (IGI, PMID:17194762, D1-D2 heteromer) kept non-core; the heteromer
  is debated, so the reference is marked DISPUTED.
- Both cilium rows TOO_GENERAL (non-motile cilium kept on IDA rows) to keep same-term actions consistent.
- Synaptic locations (presynaptic/postsynaptic membrane, glutamatergic/GABAergic/dopaminergic synapse) kept
  non-core; IBA rows were not overruled.

Limits: no deep-research file; PANTHER tree not available (PANTHER data blocked), so no IBA was overruled;
Reactome R-HSA-9654054 and R-HSA-9656244 not cached and reactome.org blocked, so their titles stay TODO;
many papers abstract-only; MGI blocked, so mouse sources behind ISS rows were not read.
