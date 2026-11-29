# FBLL1 notes

## 2026-11-29

Deep research through `just deep-research-falcon human FBLL1 --fallback perplexity-lite` could not run in this runtime because only the `claude_code` provider was available. I reviewed the fetched GOA rows, UniProt, the PTHR10335 PAINT table, the cached PANTHER 19.0 tree and PMID:39570315 manually instead.

Key conclusions:

- FBLL1 is a vertebrate fibrillarin paralog with direct 2024 evidence for guide-dependent box C/D RNA 2'-O-methyltransferase activity.
- The direct paper supports nucleolar localization, NOP56/NOP58/NHP2L1 association, broad rRNA and mRNA methylation, GAP43 mRNA stabilization and a downstream effect on neuronal differentiation.
- FBLL1 is not yet directly shown to be an SSU-processome or Cajal-body protein, and no evidence in the cache shows H2AQ104 methylation by FBLL1. Those PAINT-derived rows are left undecided or unresolved pending PAINT review rather than accepted.
- PTHR10335-entries.tsv lists the human and mouse reviewed SF6 FBLL1 leaves under PTN000818348; local inspection of the cached PANTHER 19.0 tree grouped additional mammalian FBLL1 leaves below the same node, so this is the branch to inspect if future PAINT pruning of FBL-specific activities is warranted.
