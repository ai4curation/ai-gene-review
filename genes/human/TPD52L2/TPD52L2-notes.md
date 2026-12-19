# TPD52L2 notes

Manual literature synthesis for the PTHR19307 family after the configured
Falcon and Perplexity-lite deep-research providers were unavailable.

## Cached GOA papers

- PMID:22658674 is an abstract-only HeLa mRNA-interactome capture paper. The
  abstract reports a systematic UV-crosslinking assay and 860 proteins meeting
  biochemical/statistical RBP criteria, so the TPD52L2 HDA RNA-binding row is
  kept as non-core.
- PMID:32296183 is a full-text reference map of the human binary interactome.
  Its TPD52L2 rows are still only bare protein-binding assertions, so they are
  removed under the protein-binding policy.
- The family PAINT cytoplasm row is seeded by TPD52, TPD52L1, TPD52L2 and
  chicken TPD52L1. It is a reasonable broad localization but should not be
  refined from the propagated row alone.
- UniProt infers TPD52L2 homo- or heteromeric D52-family assembly by similarity;
  the current cached direct human evidence does not establish TPD52L2-specific
  homodimerization.
- The reviewed TPD52L2 record also reports that D54 interacts with MAL2, a
  member of the MAL proteolipid family identified by two-hybrid interaction
  with TPD52-like proteins.
- The InterPro2GO carbohydrate-metabolic-process row comes from IPR012341, a
  broad 6-hairpin glycosidase-like superfamily match. The TPD52 literature and
  UniProt record do not support a glycosidase or carbohydrate pathway function
  for TPD52L2.

## Curation decisions

- Keep RNA binding as non-core.
- Keep broad cytoplasm as non-core.
- Remove the InterPro2GO carbohydrate metabolism row.
- Remove every seeded bare `GO:0005515` row as uninformative.
