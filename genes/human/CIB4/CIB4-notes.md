# CIB4 review notes

## 2026-12-12

- `just fetch-gene human CIB4` produced a full GOA file with 17 rows including the header, not a header-only failed fetch.
- `just deep-research-falcon human CIB1 --fallback perplexity-lite` was attempted for the CIB family, but the configured Falcon and Perplexity providers were unavailable in this session. The review therefore uses cached UniProt, GOA, publication and PANTHER/PAINT evidence directly.
- CIB4 has direct human evidence for calcium binding, magnesium binding and in vitro binding to the integrin alpha-IIb cytoplasmic tail from PMID:22779914.
- CIB4 has no GOA process or component rows. Its small set of `GO:0005515` rows outside the ITGA2B experiment come from large-scale interactome publications and were removed under the protein-binding policy.
