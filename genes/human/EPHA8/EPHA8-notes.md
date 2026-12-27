# EPHA8 notes

Manual curation note, 2026-12-12:

- Perplexity deep research was unavailable in this checkout, so the review uses the
  fetched UniProt record, GOA rows, the PTHR46877 PAINT slice, local publication
  caches, and the already-reviewed human EPHA/EPHB reviews as the comparators.
- EPHA8 is a plasma-membrane EphA receptor tyrosine kinase. UniProt records
  EFNA2, EFNA3, and EFNA5 as able to activate mouse Epha8 through phosphorylation
  by similarity, and the human row inherits `GO:0005004` and ephrin receptor
  signaling from the mouse ortholog.
- The PANTHER `GO:0005005` row descends from the same Bilateria node as EPHA6
  and EPHA7 and is not supported for a human EphA8 receptor. Plasma membrane and
  ephrin receptor signaling are kept, while the generic `membrane` row is
  marked too general because the review already keeps plasma-membrane rows.
- The obsolete integrin-mediated cell-adhesion term is treated as
  over-annotated. EPHA8 may regulate integrin-mediated adhesion downstream of
  EFNA5 in mouse, but the obsolete class is not a request GO can act on.
