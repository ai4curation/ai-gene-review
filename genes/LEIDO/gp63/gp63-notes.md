# gp63 curation notes

- 2026-12-08: `just fetch-gene LEIDO gp63 --uniprot-id P23223` seeded the
  P23223 review with seven GOA rows: InterPro rows for M8
  metalloendopeptidase activity, proteolysis, cell adhesion and membrane;
  UniProtKB-SubCell plasma membrane; and TreeGrafter rows for cytoplasm and
  broad peptidase activity.
- 2026-12-08: `just deep-research-falcon LEIDO gp63 --fallback
  perplexity-lite` failed because neither provider was available in this
  checkout. I recorded manual synthesis in `gp63-deep-research-manual.md`.
- 2026-12-08: Reviewed all seven rows. Accepted the M8
  metalloendopeptidase and proteolysis rows, modified generic cell adhesion to
  symbiont-to-host-cell adhesion, modified plasma membrane to external side of
  plasma membrane based on GPI anchoring, marked broad membrane and peptidase
  activity too general, and removed the TreeGrafter cytoplasm row as
  inappropriate for a signal-peptide-bearing GPI-anchored Leishmania surface
  protease.
- 2026-12-08: PTHR10942 has PAINT IBD rows for cytoplasm and broad peptidase
  activity at the eukaryotic family root. The review records a candidate PAINT
  question to split the GP63/leishmanolysin clade so it can carry the specific
  M8 metalloendopeptidase term without propagating the root cytoplasm row to
  GPI-anchored Leishmania gp63 members if GO-Central export is later extended
  to L. donovani.
