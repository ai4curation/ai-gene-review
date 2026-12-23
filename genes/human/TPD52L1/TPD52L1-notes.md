# TPD52L1 notes

Manual literature synthesis for the PTHR19307 family after the configured
Falcon and Perplexity-lite deep-research providers were unavailable.

## Cached GOA papers

- PMID:9484778 reports homo- and heteromeric D52-family interactions through
  the predicted coiled-coil domains and supports D53/TPD52L1 homodimerization.
- PMID:12963375 is abstract-only but directly states that a hD53 isoform
  carrying a 14-3-3 binding motif bound 14-3-3 beta and zeta in yeast
  two-hybrid assays and that endogenous 14-3-3 co-immunoprecipitated with
  hD53. This supports modifying the bare protein-binding rows to the specific
  `GO:0071889` 14-3-3 protein-binding term.
- PMID:14761963 is abstract-only and reports that hD53L1 physically interacts
  with the ASK1 C-terminal regulatory domain, promotes ASK1-induced apoptotic
  activity through caspase signaling, and activates JNK-mediated
  transactivation in the presence of ASK1.
- PMID:16112108 is abstract-only and reports that D53 is highly upregulated at
  G2/M in breast-cancer cell lines, that D53/14-3-3 interactions increase in
  G2/M-enriched cells, and that enforced D53 or D52 expression yields many
  multinucleated cells. That is a cell-cycle phenotype, not direct execution of
  the G2/M transition.

## Curation decisions

- Keep TPD52-family homodimerization as core.
- Keep ASK1/JNK/apoptotic-signaling regulation as non-core: the assay is
  direct for the row but it is not a broadly conserved TPD52-family function.
- Treat the G2/M row as over-annotated because the cached evidence shows
  expression timing and a mitotic-completion phenotype rather than a G2/M step.
- Remove bare `GO:0005515` rows as uninformative unless the row's own evidence
  supports a more specific binding term by MODIFY; leave each
  `supporting_entities` value on its own row.
