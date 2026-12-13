# PTGES curation notes

Seeded by the G-M human family lane from Swiss-Prot PTGES (O14684), PANTHER
PTHR10689:SF9. Automated provider deep research was unavailable in this
checkout, so the review was built manually from the cached UniProt record, GOA
seed rows, PAINT rows for PTHR10689, Reactome, and the primary PTGES papers
cached under `publications/`.

## Evidence summary

- PMID:10377395 identified human PTGES as a microsomal, membrane-bound,
  glutathione-dependent prostaglandin E synthase and showed that the activity
  was induced by IL-1 beta in A549 cells.
- PMID:10869354 is abstract-only in the cache, but the abstract identifies
  inducible membrane-associated mPGES as a terminal enzyme of the COX-2-mediated
  PGE2 biosynthetic pathway and places it in the perinuclear envelope with COX
  isozymes.
- PMID:12460774, PMID:12672824, PMID:16439136, PMID:18682561,
  PMID:26755582, and PMID:27684486 all support the same core
  glutathione-dependent conversion of PGH2 to PGE2. The 2008 and 2016
  structural/mechanistic papers also establish glutathione binding and catalytic
  residues.
- PMID:12672824 directly measured slow CDNB-conjugating activity and low
  glutathione-dependent peroxidase activity. These are real in vitro side
  activities but are much weaker than the PGE synthase reaction and are treated
  as over-annotations rather than PTGES core functions.
- PMID:12244105 and UniProt support reactions on endocannabinoid-derived PGH2-G
  and 5-HPETE. Those are retained only where they support the prostaglandin E
  synthase reaction or the low side peroxidase activity; they are not treated as
  evidence that oxidant detoxification is a PTGES cellular function.

## Annotation decisions

- Accept prostaglandin-E synthase activity, prostaglandin biosynthetic process,
  prostaglandin metabolic process, and cyclooxygenase pathway as the core PTGES
  reaction and pathway context.
- Accept glutathione binding as part of the PTGES active site.
- Accept ER and ER membrane localization; modify the generic cytoplasm transfer
  to GO:0048471 perinuclear region of cytoplasm; remove nuclear envelope lumen.
- Mark generic GO:0016020 `membrane` rows as `TOO_GENERAL` beside the accepted
  ER membrane rows.
- Mark glutathione transferase activity, glutathione peroxidase activity,
  phospholipid-hydroperoxide glutathione peroxidase activity, and the inferred
  oxidant detoxification process as `MARK_AS_OVER_ANNOTATED` side chemistry.
- Remove prostaglandin-D synthase activity and signal transduction, and remove
  all bare GO:0005515 protein-binding rows.
