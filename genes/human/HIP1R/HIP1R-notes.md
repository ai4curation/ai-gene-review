# HIP1R review notes

- Deep research via `just deep-research-falcon human HIP1R --fallback perplexity-lite` was attempted on 2026-12-09, but Falcon and Perplexity were both unavailable in this runtime and the wrapper reported only the claude_code provider. The review was therefore built manually from the cached UniProt and GOA records, PTHR10407 PAINT/node data, Reactome summaries, and the primary PMID caches fetched for the seeded GOA rows.
- The central conserved activity is clathrin-mediated endocytosis: PTHR10407 family proteins combine N-terminal phosphoinositide-binding, central clathrin or clathrin-light-chain interactions, and a C-terminal THATCH/I-LWEQ actin-binding region.
- Bare GO:0005515 protein-binding rows were left as distinct annotation rows and removed under the project protein-binding policy rather than collapsed.
