# Adss2 (mouse) review notes

- **The `GO:0004019` IDA row keyed to PMID:1939273 looks like the paralog's.** That paper cloned the
  mouse *muscle* cDNA encoding the **basic** isozyme, i.e. Adss1; the Adss1 UniProt record cites it as
  its own sequence paper (NUCLEOTIDE SEQUENCE, TISSUE=Muscle) and the Adss2 record does not cite it at
  all, while Adss1 already carries the same row. Filed to MGI as `WRONG_GENE_PRODUCT` `CHECK`
  (PROBABLE, candidate `MGI:MGI:87947`); the row itself is kept, since the activity is correct for both
  isozymes and only the abstract was read.

- **Mitochondrion rows marked as over-annotation.** The only source is a by-similarity note on pig
  ADSS2 (`UniProtKB:A4Z6H1` = PURA2_PIG, checked against UniProt) plus the subcellular-location
  mapping that follows it; the mouse record's own location is Cytoplasm and there is no presequence.

- **`Reactome:R-MMU-111519` has no cached entry and reactome.org is unreachable here**, so its
  reference title could not be fetched; the entry carries the placeholder "Reactome pathway
  R-MMU-111519" and needs filling once the service is reachable. The cytosol row it supports is
  accepted on the UniProt location.

- Undecided: `GO:0014074`, `GO:0060359`, `GO:0071257` — Ensembl Compara transfers from the rat protein
  with no readable donor evidence (the last is a muscle-contraction claim, which is the basic
  isozyme's domain).
