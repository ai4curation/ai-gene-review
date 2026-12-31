# DRD4 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `DRD4-uniprot.txt` (P21917): function, activity regulation, subunit, subcellular location, PTM, polymorphism.
- Cached publications (all abstract-only unless noted): PMID:1319557, PMID:7512953, PMID:7643093, PMID:7921596,
  PMID:8078498, PMID:8413587, PMID:9003072, PMID:9042615, PMID:9843378, PMID:12297500, PMID:15755724,
  PMID:16423344, PMID:16839358, PMID:21320289, PMID:27659709, PMID:32814053, PMID:37221270, the association
  studies PMID:11126393, PMID:11409696, PMID:12860355, PMID:12888781; full text PMID:20531939, PMID:21184734,
  PMID:29051383.
- PMID:1840645 (cloning paper) was not cached at the start; PubMed abstract read, and the validator then cached
  the abstract. It reports cloning and clozapine binding only.
- PubMed search "Rubinstein 1997 mice lacking dopamine D4 receptors supersensitive" found PMID:9323127 (abstract
  read, not cached): D4R-/- mice are less active in open field, supersensitive to ethanol, cocaine and
  methamphetamine, with elevated striatal dopamine synthesis. Cited in `reason` text only for the mouse ISS rows.
- Cached Reactome entries R-HSA-380073, R-HSA-749454, R-HSA-749456 read from HEAD (sparse checkout); R-HSA-390846
  is not cached and reactome.org is blocked, so its title stays a TODO.

Key findings:
- Core: Gi/Go-coupled dopamine receptor at the plasma membrane; dopamine inhibits forskolin-stimulated cAMP
  [source: PMID:7643093 "Dopamine stimulation of the D4 receptors resulted in a concentration-dependent inhibition of the forskolin-stimulated cyclic AMP (cAMP) levels."], pertussis-toxin sensitive [PMID:7512953].
- Epinephrine/norepinephrine are lower-potency agonists [PMID:9042615, PMID:9003072]; kept as non-core.
- Serotonin binds weakly [source: PMID:9042615 "serotonin (5-hydroxytryptamine, 5-HT) and histamine had low affinity (Ki > 1000 nM)"], so the IBA serotonin receptor activity row (deep aminergic node PTN000664111, DRD4 not a seed) and its
  inter-ontology serotonin signalling row are removed.
- Surface expression needs C-terminal palmitoylation [PMID:27659709]; DRD4 is not on primary cilia [PMID:20531939].

Decisions worth a second look:
- GO:0004993 IBA REMOVE without the phylo extract (`just phylo` needs PANTHER data, which is blocked); validation
  warns `missing_tree_evidence`.
- GO:0060158 PLC-activating dopamine signalling and GO:0051586 dopamine uptake (both on PMID:1840645) left
  UNDECIDED: the abstract does not support them and the full text was not available.
- Mouse-knockout behaviour and drug-response rows kept as non-core; CLAUDE.md has no drug-response-specific
  policy, so the IMPC-style organism-phenotype rule was applied. Human association-study rows (social behavior,
  fear response, ethanol) marked over-annotated.
- GO:0050482 arachidonate secretion MODIFY to GO:0090238 positive regulation of arachidonate secretion.

Limits: no deep-research file; PANTHER tree not available; most papers abstract-only.
