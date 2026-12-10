# TPST2 notes

Manual review for PTHR12788 focused on the primary TPST2 papers cached in this
PR and the Reactome records cited by the seeded GOA rows.

- PMID:9733778 is abstract-only locally and supports human TPST2 as the second
  functional mammalian tyrosylprotein sulfotransferase.
- PMID:23481380 is abstract-only locally after an NCBI/PMC 429 while fetching
  full text. The abstract supports the human TPST2 C4-peptide/PAP structure and
  complementary mutational analysis of the SN2-like catalytic mechanism; no
  methods or results text outside the abstract is quoted.
- PMID:25660941 is abstract-only locally and supports TPST1/TPST2 heterodimers
  and the shared orientation of human TPST2 in the trans-Golgi membrane with its
  catalytic domain facing the lumen.
- Reactome R-HSA-9668023 is a cached FVIII tyrosine-sulfation event for TPST1/2,
  while R-HSA-9668148 is a disease event for a nonsulfated F8 variant and is not
  primary positive evidence for the TPST enzymes. R-HSA-8954262 is uncached here,
  so rows sourced to it are kept on primary TPST biochemistry and topology instead
  of uncached PODXL2 event text. R-HSA-156584 is a cytosolic SULT pathway; TPST2
  consumes PAPS but the cited event is not the right Reactome source for TPST2.
- The GO_REF:0000054 ER row traces to an expressed-fusion localization pipeline.
  Because TPST2 is a type-II Golgi membrane resident and only transits through
  the ER, the ER row is marked over-annotated rather than accepted as a stable
  resident location.

`just paint-losses human TPST2` reported no IRD or IKR on the TPST2 lineage.
