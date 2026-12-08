# SIX5 notes

## 2026-12-08 manual review

- `just deep-research human SIX5 --provider perplexity` was unavailable, so the review used cached UniProt, GOA,
  PANTHER and primary-paper records.
- SIX5 is the direct human seed for PTHR10390:SF40 and has far fewer curated rows than SIX1, SIX2 or SIX4. The
  core molecular function is retained as a nuclear SIX-family Pol II DNA-binding transcription factor.
- PMID:10756185 directly supports binding of recombinant human SIX5 homeodomain to the ATP1A1 ARE, so the DNA
  binding and Pol II TF rows were accepted or refined to the specific sequence-specific Pol II terms.
- PMID:12500905 supports developmentally regulated cytoplasmic-to-nuclear localization of human Six5 and mouse
  Six1/Six5 during myogenesis; the row was kept as non-core cellular localization evidence, while unsupported
  HPA-only cytosol and nucleoplasm rows were left undecided pending the underlying images.
- The mouse satellite-cell repression annotation was left undecided for SIX5 because the local cache did not
  establish the SIX5-specific transfer strongly enough, even though UniProt by-similarity statements make the
  general transcription-factor role plausible.
