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
- PMID:20696153 supports the one-to-one mouse Six5 satellite-cell proliferation transfer: Six5 overexpression
  repressed proliferation, Six5 knockdown increased proliferation, and Six4(+/-)Six5(-/-) satellite cells
  proliferated to higher density. The row is kept as a supported but non-core adult muscle-regeneration role.
