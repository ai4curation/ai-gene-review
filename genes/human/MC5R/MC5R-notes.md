# MC5R notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `MC5R-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `MC5R-goa.tsv`. Full text is cached only for PMID:37524700 (the
  2023 cryo-EM structures of MC3R and MC5R); PMID:7739752, PMID:19329486 and PMID:19428994 are
  abstract-only.
- Provider deep research was not available for this review, so there is no `MC5R-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `MC5R-phylo.yaml`. IBA rows were kept unless gene-specific evidence argued
  against them.
- Reactome was not reachable, so the Reactome plasma membrane rows carry placeholder titles and a note.
- Most of MC5R's physiology (exocrine secretion, thermoregulation, immune role) reaches human through
  Compara and ISS transfers from mouse. The mouse knockout papers behind them are not cached, so those
  rows were judged from UniProt's by-similarity statements and PMID:37524700, which repeats them.

## Open questions kept in review reasons

### GO:0050777 negative regulation of immune response (IEA and ISS): UNDECIDED

The cached sources say MC5R has a role in immune and inflammatory responses but none says which
way. The negative direction comes only from the mouse source annotation, whose paper is not in
the cache, and no human experiment is cited. Alpha-MSH is broadly anti-inflammatory, so the direction
is plausible but unchecked. What would settle it: the mouse paper behind the source annotation, or any
study measuring an immune readout after MC5R loss or selective MC5R agonism.

### Other points

- Exocrine (positive regulation of exocytosis) and temperature homeostasis rows are kept as non-core:
  the role is credible (MC5R antagonists are being developed for seborrhoea and acne) but rests on the
  uncached mouse work, and the secretory mechanism is not described in the cached sources.
- GO:0007218 neuropeptide signaling pathway is kept as non-core here, unlike MC2R and MC3R where it is
  accepted: it follows from corticotropin receptor activity, but MC5R's main ligand is alpha-MSH and it
  is expressed mostly outside the brain.
- Calcium ion binding (GO:0005509) was added from PMID:37524700, which resolves a Ca2+ ion in the
  ligand pocket and shows that it raises alpha-MSH potency; it serves the receptor activity and is not
  a separate core function.
- Hormone binding was refined to peptide hormone binding (GO:0017046), and GO:0007187 to adenylate
  cyclase-activating GPCR signalling (GO:0007189).
