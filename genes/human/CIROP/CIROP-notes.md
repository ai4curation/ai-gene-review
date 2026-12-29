# CIROP curation notes

## 2026-12-04

- Seeded human CIROP and LMLN because both reviewed human members of PTHR10942 lacked
  completed reviews; cross-checked the existing Leishmania major gp63 review as a
  parasite surface-protease comparator for PTHR10942:SF0.
- `just deep-research-falcon human CIROP --fallback perplexity-lite` failed before
  writing a provider file: the configured Falcon/Perplexity providers were unavailable
  and only `claude_code` was present through `agentapi`.
- No GO-CAM in `gocams/index.tsv` uses CIROP or LMLN, and the two human family members
  have different cellular contexts rather than forming a reusable multi-part biological
  module.
- The only direct CIROP paper cached here is abstract-only. The GO:0061966 row is kept
  from its zebrafish/Xenopus LRO expression and loss-of-function evidence plus the
  human recessive situs cases; no more granular proteolytic substrate or membrane
  compartment can be asserted for human CIROP from the cached abstract.
