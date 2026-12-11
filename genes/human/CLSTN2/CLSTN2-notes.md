# CLSTN2 notes

## 2026-12-04

- Seeded with `just fetch-gene human CLSTN2`; the GOA file has 21 data rows and is not header-only.
- `just deep-research-falcon human CLSTN2 --fallback perplexity-lite` could not create a provider report because the Falcon and Perplexity providers were unavailable in this runtime. This review uses the cached UniProt flat file, GOA, PANTHER/PAINT data, and CLSTN3 primary literature.
- CLSTN2 has no PMID-backed GOA rows in the current GOA snapshot. Its annotations are InterPro, UniProt SubCell, UniProt ISS from mouse Clstn2, Ensembl GO_REF:0000107 from mouse Clstn2, or PAINT IBAs from the calsyntenin root.
- The core conserved calls are postsynaptic membrane/density localization, cell-cell adhesion mediator activity, and positive regulation of synapse assembly. The Ensembl associative-learning and inhibitory-synapse rows are kept out of core: associative learning is a behavioral phenotype, and inhibitory synapse assembly reflects redundant calsyntenin-family support rather than a CLSTN2-specific core process.
