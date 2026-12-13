# PSMB1 manual review notes

Provider deep research was attempted with the standard Falcon recipe and `perplexity-lite` fallback, but this checkout exposes only the `claude_code` deep-research provider. Per the lane rule against extra sub-workers, this review instead uses the fetched UniProt record, the cached GOA PMIDs, Reactome event summaries, and the `PTHR32194` PAINT table directly.

PSMB1 encodes the constitutive beta6 subunit of the 20S proteasome core particle. It is a non-catalytic beta-ring structural subunit rather than one of the proteolytic beta1, beta2, or beta5 active-site chains, so `GO:0140756` structural constituent of proteasome and beta-subunit complex membership are the best molecular/cellular summaries. The current PAINT table has no IRD/IKR on the PSMB1 lineage.

The GOA row set is dominated by repeated cytosol/nucleoplasm Reactome TAS rows and large batches of high-throughput `GO:0005515` protein-binding rows. The Reactome rows are retained as location contexts for many substrate-degradation events. Bare protein-binding rows are removed under the generic protein-binding policy because the binding term itself adds no functional information beyond the better-supported 20S core membership.
