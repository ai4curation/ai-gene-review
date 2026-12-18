# TPD52L3 notes

Manual literature synthesis for the PTHR19307 family after the configured
Falcon and Perplexity-lite deep-research providers were unavailable.

## Cached GOA papers

- PMID:16631610 is abstract-only and identifies hD55/TPD52L3 as a
  testis-specific, adult-testis-enriched TPD52-family protein. The abstract
  reports yeast two-hybrid and GST pull-down evidence that hD55 interacts with
  hD52, hD53, hD54 and itself.
- PMID:25416956, PMID:33961781 and PMID:40205054 are high-throughput
  proteome-scale interactome or multimodal cell-map papers. Their GOA rows on
  TPD52L3 are generic `GO:0005515` protein-binding rows rather than specific
  molecular functions.
- The PTHR19307 cytoplasm IBD node is inherited by TPD52L3 but is seeded by
  other family members; it is a broad localization and not a testis-specific
  subcellular assertion.

## Curation decisions

- Add `GO:0042803 protein homodimerization activity` from PMID:16631610 so the
  self-interaction is represented by a specific term rather than by bare
  protein binding.
- Keep the inherited cytoplasm row as non-core.
- Remove seeded bare `GO:0005515` rows as uninformative unless the row's own
  evidence supports a more specific binding term by MODIFY; preserve each
  separate GOA row.
