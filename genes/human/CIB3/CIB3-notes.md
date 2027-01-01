# CIB3 review notes

## 2026-12-12

- `just fetch-gene human CIB3` produced a full GOA file with 68 rows including the header, not a header-only failed fetch.
- `just deep-research-falcon human CIB1 --fallback perplexity-lite` was attempted for the CIB family, but the configured Falcon and Perplexity providers were unavailable in this session. The review therefore uses cached UniProt, GOA, publication and PANTHER/PAINT evidence directly.
- CIB3 has direct human evidence for calcium binding, magnesium binding and in vitro binding to the integrin alpha-IIb cytoplasmic tail from PMID:22779914.
- The `GO:0055074` calcium ion homeostasis IBA at `PTN002347490` is over-propagated into the vertebrate CIB3 clade. The source seeds are CIB2-like calcium-homeostasis genes, while purified CIB3 metal binding only supports ligand binding and not a cellular homeostasis process.
- The remaining protein-binding rows are BioPlex or HuRI-style IPI rows to generic interactome partners; they were removed as uninformative bare `GO:0005515` rows.
