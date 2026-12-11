# KDM6A notes

- Deep research was attempted with `deep-research-falcon --fallback perplexity-lite`, but only the `claude_code` provider was configured, so both Falcon and Perplexity failed before producing provider research.
- Review decisions are based on the GOA/UniProt seed, cached primary KDM6A papers, Reactome events, and the generated PTHR14017 phylogenetic summaries.
- The core kept activity is H3K27me2/H3K27me3 demethylation on nuclear MLL3/4-associated chromatin. The protein-binding rows are bare interactions and were removed under repository policy.
- PAINT places `GO:0000978` and `GO:0031490` at the eukaryotic node from KDM6A/UTY seeds far below the node; these are marked over-propagated in the gene review and disputed in the family review.
- Reactome ContentService was checked on 2026-12-11 for `R-HSA-4754187`, `R-HSA-5661121`, `R-HSA-9821410`, and `R-HSA-9821412`; each event returned `nucleoplasm` as its top-level compartment.
