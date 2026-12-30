# HTR7 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR7-uniprot.txt` (P34969): function, subcellular location, alternative products, tissue specificity.
- Cached publications (abstract-only unless noted): PMID:8226867 (human cloning), PMID:8398139 (rat cloning and
  circadian pharmacology), PMID:22448645 (N-glycosylation), PMID:35714614 (structure), PMID:30021884 (nuclear
  XL-MS); full text PMID:19486527 (SUV420H2 TAP/MS).
- Cached Reactome entries R-HSA-379044, R-HSA-744886, R-HSA-744887, R-HSA-9706390 read from HEAD; R-HSA-390931
  not cached (reactome.org blocked), title left as TODO.

Key findings:
- Core: Gs-coupled serotonin receptor [source: PMID:8226867 "5-HT produced a dose-dependent (EC50 = 992 nM) stimulation (approximately 20-fold) of cAMP accumulation in transiently transfected cells"]; at the cell surface independent
  of N-glycans [PMID:22448645].
- Proposed vascular relaxant receptor [PMID:8226867]; circadian phase advances in SCN pharmacologically matched
  to 5-HT7 [PMID:8398139] (kept non-core).

Decisions worth a second look:
- InterPro2GO smooth muscle contraction and vasoconstriction rows REMOVE: HTR7 mediates Gs/cAMP-driven
  relaxation, so the family-signature mapping to contractile terms is wrong for this receptor (a candidate for an
  InterPro2GO mapping report on IPR001069).
- Trans-Golgi network membrane (Reactome RHOBTB3 event) marked over-annotated as trafficking, not residence.
- MATR3 protein-binding rows (TAP/MS and nuclear XL-MS) removed; their relevance to a plasma membrane receptor is
  doubtful.

Limits: no deep-research file; PANTHER tree not available (no IBA overruled); papers mostly abstract-only.
