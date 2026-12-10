# TPST1 notes

Manual review for PTHR12788 focused on the primary TPST1 papers cached in this
PR and the Reactome records cited by the seeded GOA rows.

- PMID:9501187 is abstract-only locally and supports TPST1 as the cloned human
  370-aa type-II transmembrane enzyme that catalyzes tyrosine O-sulfation from
  PAPS.
- PMID:16859706 is abstract-only locally and supports TPST1 Golgi localization,
  N-glycosylation, and transmembrane-domain-dependent trans-Golgi retention.
- PMID:28821720 has full text cached and supports human TPST1 catalytic-domain
  structures with complement C4 and gastrin substrate peptides and a TPST1
  homodimer interface that completes the active site.
- PMID:25660941 is abstract-only locally and supports TPST1/TPST2 heterodimers
  and the shared topology in the trans-Golgi membrane.
- Reactome R-HSA-9668023 is a cached FVIII tyrosine-sulfation event for TPST1/2,
  while R-HSA-9668148 is a disease event for a nonsulfated F8 variant and is not
  primary positive evidence for the TPST enzymes. R-HSA-8954262 is uncached here,
  so rows sourced to it are kept on primary TPST biochemistry and topology instead
  of uncached PODXL2 event text. R-HSA-156584 is a cytosolic SULT pathway; TPST1
  consumes PAPS but the cited event is not the right Reactome source for TPST1.

`just paint-losses human TPST1` reported no IRD or IKR on the TPST1 lineage.
