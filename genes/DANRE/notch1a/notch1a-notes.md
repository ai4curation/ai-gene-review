# notch1a (Danio rerio, P46530) — curation notes

- Swiss-Prot P46530, Neurogenic locus notch homolog protein 1; PANTHER PTHR45836 (SLIT HOMOLOG) /
  PTHR45836:SF23 (NEUROGENIC LOCUS NOTCH HOMOLOG PROTEIN 1). Co-ortholog (with notch1b) of NOTCH1.
- deadly seven (des) mutant = notch1a; somitogenesis defects (PMID:9007237, 15766754, 20637620).
- HSC: [source: PMID:25230933 "The orthologues of the murine Notch1 receptor, Notch1a and Notch1b, are each required intrinsically to fate HSCs, just prior to their emergence from aortic hemogenic endothelium."]; [source: PMID:25416946 "Synergy experiments depleting Notch1a and Tnfr2 combinatorially indicate that Notch1a is likely the receptor on HSCs that binds to the Jag1a ligand presented by aortic endothelial cells."]
- Ligand endocytosis: [source: PMID:19056830 "like Mib1, Notch regulates endocytosis of specific ligands."]
- IBA node: PTN004393524 (Notch signaling pathway; Notch binding).
- Decisions: signaling receptor activity -> MODIFY to transmembrane signaling receptor activity;
  cilium assembly (ISS) marked over-annotated; high-level ARBA terms marked over-annotated;
  developmental IMP/IGI rows kept non-core.
- Deep research: notch1a-deep-research-falcon.md present (falcon), cited.

## Re-review of REMOVE / MARK_AS_OVER_ANNOTATED calls (2026-12-26)

Part of a sweep over the DANRE reviews with the most REMOVE and MARK_AS_OVER_ANNOTATED actions, re-checking each call against the primary sources.

- **Four ARBA rows: MARK_AS_OVER_ANNOTATED -> TOO_GENERAL.** GO:0009792 and GO:0048646 are entailed by the kept somitogenesis (GO:0001756) rows, GO:0045597 by positive regulation of mesodermal cell fate specification (GO:0048337), GO:0048568 by hypochord development (GO:0055016). Their own reasons said "uninformative high-level term", which is TOO_GENERAL, not an over-annotation.
- **GO:0060271 cilium assembly (ISS): MARK upheld, donor corrected.** UniProtKB:A2RUV0 is *Xenopus tropicalis* notch1, not "mammalian NOTCH1", and its evidence is IMP from "The heterotaxy gene GALNT11 glycosylates Notch to orchestrate cilia type and laterality" (PMID:24226769), i.e. which type of cilium forms at the left-right organizer. Zebrafish Notch does affect cilia [source: PMID:20876649 "In deltaD zebrafish mutants, cilia length is reduced in Kupffer's vesicle and can be rescued by the ciliogenic factor foxj1a"], but through foxj1a-dependent transcription and on a ligand, not notch1a, and not through axoneme assembly.

## PR review response (2026-12-29)

- The `GO:0009792` and `GO:0045597` reasons said the kept terms are "placed under" them without naming the route. Re-derived from the GO release: somitogenesis and neural plate development are both `part_of` chordate embryonic development (`GO:0043009`), which `is_a` embryo development ending in birth or egg hatching; positive regulation of mesodermal cell fate specification reaches `GO:0045597` through positive regulation of mesodermal cell differentiation (`GO:1905772` — this bullet first said `GO:1905770`, which is the plain *regulation* term; see the correction below). The relabels stand; the routes are now stated.
- The `PMID:24226769` support quoted the paper's title, which validates but is not evidence. Replaced with the abstract sentence that carries the argument [source: PMID:24226769 "galnt11 or notch1 depletion increases the ratio of motile cilia at the expense of immotile cilia and produces a laterality defect reminiscent of loss of the ciliary sensor Pkd2"].

### Follow-up (same day): corrected GO id

- The `GO:0045597` reason named the intermediate term as `GO:1905770`. That id is **regulation** of mesodermal cell differentiation; the positive term the path runs through is **`GO:1905772`**. The id had been inferred from the label rather than looked up, which is exactly what the project forbids; the entailment itself was verified and is unchanged (positive regulation of mesodermal cell fate specification `is_a` `GO:1905772` `is_a` `GO:0045597`).
