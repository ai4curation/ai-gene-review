# ME2 curation notes

- Seeded `ME2` for the human malic enzyme family split covering `ME1`, `ME2`, and `ME3` in PANTHER:PTHR23406.
- Deep research was unavailable in this environment from the ME1 provider check; the malic enzyme reviews are being built from cached UniProt and GOA records, PANTHER family metadata, and primary publications.
- ME2 is the mitochondrial NAD-dependent paralog. PMID:1993674 cloned human mitochondrial
  NAD(+)-dependent ME2 and expressed the processed protein in E. coli with the
  kinetic and allosteric properties of purified enzyme. PMID:12121650 solved human
  m-NAD-ME bound to ATP, Mn2+, tartronate and fumarate, showing the allosteric
  ATP/fumarate regulatory layout. PMID:23334421 perturbed human ME2 in cells and
  used an NAD+/malate mitochondrial extract assay to measure ME2 activity.
- PANTHER now records an IRD for `GO:0004473` at PTN002764533, so the stale ME2
  IBA row that descends from the older PTN000601052 NADP-dependent node was removed
  and marked as agreeing with the PAINT loss. The NADP phenotype from PMID:23334421
  was marked over-annotated as `regulation of NADP metabolic process`; ME2's reviewed
  core is NAD-dependent malate decarboxylation in the mitochondrial matrix. Oxaloacetate
  decarboxylase rows were kept as non-core.
