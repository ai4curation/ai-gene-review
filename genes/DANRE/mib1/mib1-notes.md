# mib1 (Danio rerio, Q804S5, Mind bomb) — curation notes

- Swiss-Prot Q804S5, E3 ubiquitin-protein ligase mib1 (EC 2.3.2.27), 1030 aa; MZM/ZZ N-terminal
  ligand-binding region, ankyrin repeats, three RING fingers.
- E3 activity: [source: PMID:17196985 "a C-terminal-most RING finger-dependent E3 ubiquitin ligase activity"]; Delta binding/ubiquitination/endocytosis: [source: PMID:15013799 "Mind bomb protein displays E3 ubiquitin ligase activity in vitro and that it is associated with Delta and enhances its ubiquitination and internalization in transfected cells"].
- Trans-activation vs cis-inhibition: [source: PMID:26020642 "While Mib1-mediated endocytosis of DeltaD is essential for effective activation of Notch in a neighboring cell (in trans) it is not required for DeltaD to inhibit function of Notch receptors in the same cell (in cis)."]
- Phenotype: [source: PMID:9806913 "diagnostic of a failure of Delta-Notch signalling"]; also Jagged2-
  dependent pronephric patterning is mib-dependent (PMID:17287248).
- Non-Notch substrates: [source: PMID:24714733 "Both Mib and Mib2 can ubiquitylate Trabid and Fih-1"].
- IBA nodes: PTN001197468 (ubiquitin protein ligase activity, cytoplasm, protein ubiquitination);
  PTN008608909 (endocytosis, Notch signaling pathway).
- Decisions: all generic protein binding IPIs removed; positive regulation of protein
  ubiquitination -> MODIFY protein ubiquitination; ~100 developmental IMP/IGI rows kept non-core.
- Deep research: falcon (600 s wrapper timeout, but the client completed): mib1-deep-research-falcon.md present and cited.

## Re-review of REMOVE / MARK_AS_OVER_ANNOTATED calls (2026-12-26)

Part of a sweep over the DANRE reviews with the most REMOVE and MARK_AS_OVER_ANNOTATED actions, re-checking each call against the primary sources.

- **GO:0042802 identical protein binding (IPI): REMOVE -> KEEP_AS_NON_CORE.** The protein-binding removal policy covers bare GO:0005515 only, and the previous reason did not dispute the interaction, only its functional significance. The cached entry for PMID:17196985 is abstract-only, so the full text's evidence cannot be judged here.
- **GO:0032991 protein-containing complex (IPI): MARK -> TOO_GENERAL**, since the review keeps part_of ubiquitin ligase complex (GO:0000151). The WITH entry ZFIN:ZDB-GENE-030616-450 is epb41l5 (Moe), so the evidence is for a Mib-Moe complex [PMID:21262462].
- The eleven bare GO:0005515 REMOVE rows are upheld by policy.
- **Cytoplasm policy clean-up** (not part of the flagged set): four ACCEPTed GO:0005737 rows became KEEP_AS_NON_CORE (no more precise location is asserted anywhere in the review, so they are not redundant, and the evidence does not resolve the compartment), and cytoplasm was dropped from `core_functions.locations`, leaving plasma membrane. Clears five validator warnings.

## PR review response (2026-12-29)

- The cytoplasm reasons said no more precise location under cytoplasm is asserted anywhere in the review. The review does carry a `located_in` centriolar satellite (`GO:0034451`) row; the conclusion holds because the cytoplasm policy deliberately leaves the centrosome family out of the terms that make a cytoplasm row uninformative, and the reasons now say so rather than leaving the next reviewer to re-derive it.
