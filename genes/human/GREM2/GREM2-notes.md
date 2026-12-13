# GREM2 curation notes

## Evidence review

- `just deep-research-falcon human GREM2 --fallback perplexity-lite --timeout 600` could not reach Falcon or Perplexity; the review was built manually from cached UniProt, GOA, and PANTHER/phylo records.
- GREM2 is a secreted DAN-family BMP antagonist. The UniProt record reports homodimerization and interactions with BMP2, BMP4, and BMP7 by similarity, consistent with the PTHR15283 BMP-binding IBD.
- The curated function was kept conservative because the local cache did not contain human GREM2 primary literature. Rows for BMP binding and extracellular localization are supported by UniProt text plus PAINT; broader developmental outcomes are kept as non-core or marked over-annotated when the evidence only follows from BMP antagonism.
- GREM2 inherited the PTHR15283 root `GO:0048018` receptor ligand activity IBA, but the conserved family mechanism is sequestration of BMP receptor ligands, not receptor agonism. Without direct VEGFR2/KDR-like evidence for GREM2, those rows are treated as PAINT over-propagation.
