# EPHB2 notes

Manual curation note, 2026-12-12:

- Perplexity deep research was unavailable in this checkout, so the review uses the
  fetched UniProt record, GOA rows, the PTHR46877 PAINT slice, local publication
  caches, and the already-reviewed human EPHA/EPHB reviews as the comparators.
- EPHB2 is a plasma-membrane EphB receptor tyrosine kinase for
  membrane-spanning ephrin-B ligands. Its curated GOA set combines this direct
  receptor function with extensive orthology-propagated developmental,
  neuronal, immune, platelet, and amyloid-beta-context rows.
- The `GO:0005005` PANTHER row is correct for EPHB2 despite being overbroad on
  most EphA receptors: EPHB2 is in the EphB2 subfamily and is the intended
  receptor class for transmembrane ephrin-B ligands.
- The `PMID:34742300` UniProt localization row is a receptor/ligand mix-up. The
  paper identified shed ephrin-B2, the EFNB2 ligand, as a Helicobacter pylori
  HtrA substrate; it did not assay the EPHB2 receptor.
