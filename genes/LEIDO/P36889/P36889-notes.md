# P36889 curation notes

- 2026-12-08: `just fetch-gene LEIDO P36889` seeded the P36889 review with
  four GOA rows: the UniProt EC/Rhea/PANTHER row for
  adenosylhomocysteinase activity, the UniProtKB-SubCell cytoplasm row and
  TreeGrafter rows for cytosol and L-methionine cycle.
- 2026-12-08: `just deep-research-falcon LEIDO P36889 --fallback
  perplexity-lite` failed because neither provider was available in this
  checkout. I recorded manual synthesis in `P36889-deep-research-manual.md`.
- 2026-12-08: PTHR23420 has a supported descendant loss of
  adenosylhomocysteinase activity on the vertebrate AHCYL subtree, but P36889
  is a canonical PTHR23420:SF0 L. donovani SAHH/AdoHcyase rather than an
  AHCYL-like regulator.
- 2026-12-08: Reviewed all four GOA rows. Accepted
  adenosylhomocysteinase activity, cytosol and L-methionine cycle, and marked
  the UniProt cytoplasm row too general once the specific TreeGrafter cytosol
  row was accepted.
