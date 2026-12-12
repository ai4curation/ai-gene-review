# P84066 curation notes

- 2026-12-12: `just fetch-gene LEIMA P84066` seeded four IEA rows from the
  DTD-family InterPro signature, UniProtKB-SubCell and GOC logical inference.
  `just fetch-gene-pmids LEIMA P84066` found no GOA PMIDs.
- 2026-12-12: Perplexity deep research was unavailable in this environment
  (`agentapi` not on `PATH`), so the evidence survey was written as
  `P84066-deep-research-manual.md`.
- 2026-12-12: `just phylo LEIMA P84066` could not run because
  `.cache/panther_release/PANTHER19.0.sqlite` was missing. `just paint-losses
  LEIMA P84066` reported that P84066 is not a leaf of PTHR10472 and found no
  IRD or IKR loss on this gene's lineage.
- 2026-12-12: Recorded a candidate PAINT/GO-Central scope query for P84066
  because UniProt places it in PTHR10472:SF1 and the PTHR10472 PAINT root rows
  for `GO:0051500` and `GO:0006399` would be appropriate for a resolved L. major
  ATD/DTD2 leaf, but the current seeded GOA snapshot contains only InterPro2GO
  and UniProtKB-SubCell IEA rows.
