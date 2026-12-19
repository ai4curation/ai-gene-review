# EPHA7 notes

Manual curation note, 2026-12-12:

- Perplexity deep research was unavailable in this checkout, so the review uses the
  fetched UniProt record, GOA rows, the PTHR46877 PAINT slice, local publication
  caches, and the already-reviewed human EPHA/EPHB reviews as the comparators.
- EPHA7 is a plasma-membrane EphA receptor tyrosine kinase for GPI-anchored
  ephrin-A ligands. The full-length isoform is a single-pass transmembrane
  receptor with a cytoplasmic kinase domain; the soluble EPHA7-S decoy isoform
  is biologically important in follicular lymphoma but is not itself evidence
  for transmembrane receptor activity.
- The `GO:0005005` IBA is the same overbroad PTHR46877 Bilateria assertion seen
  on other EphA receptors. EPHA7 belongs to the EphA7 subfamily and already
  carries `GO:0005004` rows transferred from the mouse ortholog, so the B-ligand
  term should not be kept.
- The `PMID:36115835` IntAct rows are PDZ-domain/PBM affinities and are more
  specific than bare `protein binding`. The AP-MS/BioID `PMID:35384245` rows
  are refined only where the partner identity independently resolves the binding
  mode, such as another Eph receptor or a PDZ-domain protein also seen in
  `PMID:36115835`.
