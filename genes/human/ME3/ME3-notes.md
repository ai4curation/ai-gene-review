# ME3 curation notes

- Seeded `ME3` for the human malic enzyme family split covering `ME1`, `ME2`, and `ME3` in PANTHER:PTHR23406.
- Deep research was unavailable in this environment from the ME1 provider check; the malic enzyme reviews are being built from cached UniProt and GOA records, PANTHER family metadata, and primary publications.
- PMID:7818469 has a PMC record, but the publisher blocked XML and HTML full-text retrieval; the local cache is abstract-only, so rows citing it need either other row-specific support or an honest `UNDECIDED`.
- ME3 is the mitochondrial NADP-dependent paralog. The accessible abstract of
  PMID:7818469 reports purification of the mitochondrial NADP(+)-dependent enzyme,
  use of partial bovine sequence to isolate a full-length human cDNA, and E. coli
  expression of a recombinant human protein with the same kinetic properties as
  the purified bovine heart enzyme. Direct curation therefore kept the NADP-dependent
  malic enzyme rows and the root mitochondrion row from PMID:7818469, while matrix
  rows were anchored to UniProt and Reactome.
- The generic `GO:0004470` IDA row was modified to `GO:0004473`; the InterPro
  generic row was accepted at the parent term. The exact NAD-binding row from
  InterPro was removed because IPR012302 names a generic NAD(P)-binding malic-enzyme
  domain but ME3 is NADP-specific. The Rhea oxaloacetate row was kept as a non-core
  inferred side reaction rather than promoted into the core mitochondrial ME3 function.
