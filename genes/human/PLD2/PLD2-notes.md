# PLD2 curation notes

- 2026-12-10: Seeded the human PTHR18896 review with `just fetch-gene human PLD2`, regenerated the PANTHER 19.0 phylogenetic extract, and reviewed the cached GOA rows together with the PTHR18896 PAINT slice.
- 2026-12-10: `just deep-research-perplexity-lite human PLD2` could not run in this checkout because the installed deep-research client advertised only the `claude_code` provider; to avoid adding a child worker, this review was based on UniProt, GOA, PANTHER/PAINT, Reactome, cached PubMed records and manual notes instead.
- 2026-12-10: `just paint-losses human PLD2` reported no IRD or IKR loss on the human PLD2 lineage.
