# mab-5 review notes (2026-12-12, DRAFT)

Accession P10038, WB:WBGene00003102. Fetch: 29 GOA annotations seeded, 29 reviewed
plus 2 NEW (GO:0001228 activator, GO:0001227 repressor MF terms) = 31 rows.
WormBase MOD description fetched (`mab-5-deep-research-wormbase.md`), assessed
accurate in reference_review.

## Regulatory sign (key question)
MAB-5 is neither a pure activator nor pure repressor; sign is target/context
dependent in C. elegans itself:
- Activator: MAB-5/CEH-20 directly regulates egl-1 transcription to initiate
  PCD (PMID:16421192); necessary for sem-2 M-lineage enhancer activity
  (PMID:21307099). IMP GO:0045944 kept ACCEPT.
- Repressor: associates with lin-39 promoter, downregulates lin-39/mig-13 in
  QL descendants (PMID:23784779, added; not in GOA seed). IMP GO:0000122 kept
  ACCEPT, but its cited PMID:12679110 abstract says mab-20 reporter was
  unaffected in mab-5 mutants — flagged DISPUTED in reference_review; no
  REMOVE from abstract-only cache.
- IBA GO:0045944 at PTN002518650 is self-seeded by WB:WBGene00003102, so
  positive sign is not a blind transfer from other Hox (fly Antp/Ubx, mouse).
  Same node seeds cis-regulatory binding and A/P pattern, also self-seeded.
  No IBA REMOVE/MODIFY, so `just phylo` not run; `.cache/panther_release`
  absent on this machine (checked 2026-12-12).

## Core vs non-core
Core: GO:0000978 binding, GO:0009952 A/P pattern, GO:0045944 + GO:0000122
(both signs), nucleoplasm, Pol II regulator complex. Non-core: mesodermal
fate, epithelial proliferation, male tail morphogenesis, neuroblast migration.
TOO_GENERAL: sign-neutral/parent MF and process terms entailed by specific
rows (incl. GO:0000981 once sign-specific NEW terms are proposed).
No protein-binding (GO:0005515) row and no cytoplasm row in GOA seed.
