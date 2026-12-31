# KDM4E (human, B2RXH2) notes

## 2026-12-06 - Initial PTHR10694 family review

No provider deep-research file was generated for this pass. The review was built
from the UniProt and GOA imports, the merged human KDM4C precedent in this
PTHR10694 family, PAINT provenance, GOA-cited primary papers, and cached Reactome
events.

### Family and evidence

- KDM4E/KDM4DL is a short KDM4/JMJD2 paralog with the catalytic JmjN/JmjC region
  but without the PHD and double-Tudor reader modules found in KDM4A-C.
- Hillringhaus et al. directly assayed human KDM4E and found that the KDM4D/E
  side of the family accepted H3K9 but not H3K36, whereas KDM4A/B/C accepted both
  substrates.
- Jack et al. identified H3K56me3 as a heterochromatin mark and found human
  KDM4L/KDM4E and mouse Jmjd2E demethylate H3K56me3 as well as H3K9me3
  [source: PMID:23451023 "hKDM4L as novel, functionally active enzymes that catalyze the removal of two methyl groups from trimethylated H3K9 and K56"].

### Review decisions

- H3K9 activity is accepted and generic H3K9 rows are narrowed to `GO:0140684`
  H3K9me2/H3K9me3 demethylase activity.
- H3K56me2/H3K56me3 demethylase activity is added as the second core catalytic
  activity for KDM4E.
- The PAINT H3K36 activity is marked over-annotated because the KDM4D/E paralog
  split argues against H3K36 demethylation for KDM4E.
- The Reactome R-HSA-9817936 nucleoplasm row is left `UNDECIDED`. Its event
  title suggests embryo KDM4E expression rather than a protein-localization
  assay, but no event body was cached for direct verification.
