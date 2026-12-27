# EPHA6 notes

Manual curation note, 2026-12-12:

- Perplexity deep research was unavailable in this checkout, so the review uses the
  fetched UniProt record, GOA rows, the PTHR46877 PAINT slice, local publication
  caches, and the already-reviewed human EPHA/EPHB reviews as the comparators.
- EPHA6 is a canonical single-pass EphA receptor tyrosine kinase with an
  extracellular Eph ligand-binding domain, a cytoplasmic kinase domain, a SAM
  domain, and a C-terminal PDZ-binding motif. UniProt describes the receptor as
  binding GPI-anchored ephrin-A ligands by similarity; the fetched GOA lacks the
  specific `GO:0005004` row and instead inherits `GO:0005005` from the
  PTHR46877 Bilateria node.
- The `GO:0005005` IBA is not safe for EPHA6. All four PAINT seeds for that term
  resolve to a vertebrate branch below PTN000699977, and their nearest human
  seeds are EphB receptors, not the EphA6 subfamily.
- The `PMID:36115835` IntAct rows come from a fragmentomics experiment measuring
  PDZ domains against C-terminal PDZ-binding motifs. EPHA6 carries a predicted
  C-terminal PBM, so these rows can be refined from bare `protein binding` to
  `PDZ domain binding`.
