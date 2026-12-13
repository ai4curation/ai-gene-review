# KDM6B notes

- Deep research was attempted with `deep-research-falcon --fallback perplexity-lite`, but only the `claude_code` provider was configured, so both Falcon and Perplexity failed before producing provider research.
- Review decisions are based on the GOA/UniProt seed, cached KDM6B papers, Reactome events, and the generated PTHR14017 phylogenetic summaries.
- The core kept activity is nuclear H3K27me2/H3K27me3 demethylation. Developmental, inflammatory, and thermogenic process rows were kept only where a cached paper or curated text supported the asserted context.
- Several Ensembl electronic projections had no accessible supporting primary evidence in the local cache and were left undecided rather than removed.
- Reactome ContentService was checked on 2026-12-11 for `R-HSA-3222546`, `R-HSA-3222593`, `R-HSA-4754187`, `R-HSA-5661121`, and `R-HSA-8979071`; each event returned `nucleoplasm` as its top-level compartment.
