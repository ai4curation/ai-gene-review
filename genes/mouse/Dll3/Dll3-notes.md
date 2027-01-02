# Dll3 (mouse) review notes

UniProt O88516 (DLL3_MOUSE), Delta-like protein 3, 592 aa, type I membrane protein.
PANTHER PTHR24044 (NOTCH LIGAND FAMILY MEMBER), subfamily PTHR24044:SF420. MGI:1096877.
Notch-module role: **divergent DSL ligand acting as a cell-autonomous (cis) inhibitor of Notch**;
does not activate Notch in trans.

## Divergent structure
- Most divergent Delta homologue [source: PMID:9272948 "Dll3 is the most divergent Delta homologue identified to date."]
  UniProt/InterPro: Notch_ligand_N (MNNL) domain and EGF repeats; its DSL domain is degenerate
  (InterPro lists no DSL domain IPR001774 for Dll3, unlike Dll1). Lacks the intracellular
  PDZ-binding/ubiquitination motif architecture of Dll1 (not independently verified here).

## Does not activate Notch; cis-inhibitor
- [source: PMID:16144902 "In contrast to other DSL ligands, we show that Dll3 does not activate N signaling in multiple assays."]
- [source: PMID:16144902 "Dll3 does not bind to cells expressing any of the four N receptors, and N1 does not bind Dll3-expressing cells."]
- [source: PMID:16144902 "Although Dll3 did not bind or activate N when presented in trans, it cell autonomously inhibited N signaling that was induced by other DSL ligands in CSL gene reporter, Xenopus laevis primary neurogenesis, and mouse embryonic neural progenitor differentiation assays."]
- As a Notch antagonist, Dll3 promoted Xenopus neurogenesis and inhibited glial differentiation of mouse
  neural progenitors [PMID:16144902]. This contradicts the earlier interpretation that ectopic Dll3
  inhibits primary neurogenesis as an activating ligand [source: PMID:9272948 "We confirm that Dll3 can inhibit primary neurogenesis when ectopically expressed in Xenopus, suggesting that it can activate the Notch receptor"].
- Knock-in replacing Dll1 by Dll3 does not rescue; DLL3 does not activate Notch in Drosophila wing
  [source: PMID:17664336 "Dll3 does not compensate for Dll1; DLL1 activates Notch in Drosophila wing discs, but DLL3 does not."]
  Geffers et al. did not detect DLL3 antagonism of DLL1 in mouse PSM (point of disagreement with Ladi/Chapman).

## Subcellular localisation
- Endogenous DLL3 predominantly in the Golgi, not at the PSM cell surface
  [source: PMID:17664336 "In contrast to endogenous DLL1 located on the surface of presomitic mesoderm cells, we find endogenous DLL3 predominantly in the Golgi apparatus."]
- Interacts with Notch1 in late endocytic compartment, targeting Notch1 for lysosomal degradation
  [source: PMID:21147753 "Dll3 is not presented on the surface of presomitic mesoderm (PSM) cells in vivo, but instead interacts with Notch1 in the late endocytic compartment."]
- In oocytes, DLL3 is detected at the membrane close to MIB2; co-IP with Notch2 and Gm364; Gm364 KO reduces
  DLL3 ubiquitination [source: PMID:34635817 "P Co-IP and blot showed that Notch2 interacts with DLL3."]
- Mib1 interacts with all Notch ligands including Dll3 [source: PMID:16000382 "Mib1 interacts with and regulates all of the Notch ligands, jagged 1 and jagged 2, as well as Dll1, Dll3 and Dll4."]

## Somitogenesis / disease
- pudgy (Dll3 pu) and targeted null (Dll3 neo) cause vertebral/rib malformations; disrupted segmentation clock
  [source: PMID:11923214 "the developmental origins of the skeletal defects lie in delayed and irregular somite formation, which results in the perturbation of anteroposterior somite polarity."]
- [source: PMID:9662403 "the pu mutation disrupts the proper formation of morphological borders in early somite formation and of rostral-caudal compartment boundaries within somites."]
- Human DLL3 mutation causes spondylocostal dysostosis type 1 (SCDO1) [PMID:21147753].
- No overt neural phenotype is reported for Dll3 mutants in the cached literature; neural annotations rest on
  expression and overexpression assays.

## Pathway-variant relevance
- Vertebrate-specific divergent DSL ligand; functions in cis (cis-inhibition), intracellular (Golgi /
  late endosome) rather than as a trans signal-sending ligand. Contrast with Dll1 (canonical activating
  ligand, cell surface, Mib1-dependent endocytosis).

## Deep research
Falcon deep research completed on a second run with a 2400 s timeout (Dll3-deep-research-falcon.md).
Key points consistent with primary literature: cis-inhibitor, Golgi-retained, intracellular domain lacks
lysines and the PDZ-binding motif
[source: file:mouse/Dll3/Dll3-deep-research-falcon.md "Dll3 serves primarily as a **cell-autonomous cis-inhibitor** of Notch signaling"].
Primary support for the lysine-less intracellular region: [source: PMID:18676613 "the transmembrane/intracellular domain of Dll3, which contains no lysine"].
Note tension: Chen et al. 2021 report MIB2-dependent DLL3 ubiquitination in oocytes [PMID:34635817], so
lysine-independent (or ectodomain) ubiquitination, or a context-specific mechanism, remains unresolved.

## 2026-10-12 Ortholog/family audit (Dll1, Dll3, Hes7, Rbpj)

- GOA refreshed: no new rows; coverage is complete and there are no stale entries. No human DLL3 review exists in the repo for comparison.
- DSL-family IBAs are shared with Dll1 (nodes PTN001170801 and PTN002371879). Each is judged against Dll3-specific divergence evidence, not donor count:
  - Notch binding is ACCEPTed because it rests on cis binding [source: PMID:16144902 "in contrast to trans conditions, Dll3 stably interacts with N1, but the association requires the expression of both proteins in the same cell (cis conditions)"].
  - Notch signaling pathway is MODIFIED to negative regulation of Notch signaling pathway (PROPAGATION_BAD, FUNCTIONAL_DIVERGENCE).
  - Plasma membrane is KEEP_AS_NON_CORE. Dll1 ACCEPTs plasma membrane and keeps GO:0045746 as non-core; Dll3 ACCEPTs GO:0045746 as core. This is consistent with Dll3 being a cis-inhibitor that does not activate Notch in trans.
- REMOVE of negative regulation of neurogenesis (IDA, PMID:9272948) retained. The later full-text study directly contradicts it [source: PMID:16144902 "Our findings that Dll3 does not activate N signaling in cultured cells are at odds with a previous report in which Dll3 was shown to activate N signaling when tested in X. laevis embryos"].
- No action changes in this audit. Status set to COMPLETE.
