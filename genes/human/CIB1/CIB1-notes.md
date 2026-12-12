# CIB1 review notes

## 2026-12-12

- `just fetch-gene human CIB1` produced a full GOA file with 142 data rows plus the header, not a header-only failed fetch. The `GO:0005515`/`PMID:21215777`/`UniProtKB:Q93045` row appears twice in GOA, once from IntAct and once from UniProt, and the review keeps two matching `REMOVE` entries to preserve one review entry per annotation-file row.
- `just deep-research-falcon human CIB1 --fallback perplexity-lite` was attempted for the CIB family, but the configured Falcon and Perplexity providers were unavailable in this session. The review therefore uses cached UniProt, GOA, publication and PANTHER/PAINT evidence directly.
- CIB1 is the diversified SF3 paralog in PTHR45791. Its PAINT rows for `GO:0043495`, CIB1-specific neuronal and sarcolemmal locations, and calcineurin/NFAT signaling all sit at the therian SF3 node `PTN000551386`, so those rows were treated as a CIB1-specific propagation cluster rather than family-wide CIB biology.
- The crowded `GO:0005515` rows are mostly large-scale IntAct interactome rows. They are handled as uninformative bare protein binding under the protein-binding policy, except for the ITGA2B, ITGAV and ITGA5 rows that are refined to `GO:0005178` integrin binding based on CIB1-specific integrin evidence. The TMC6/TMC8 rows are removed as generic MF assertions while the TMC6-TMC8-CIB1 trimer is recorded in `core_functions.in_complex`.
- The two `GO:0005654` nucleoplasm rows were kept as contextual by citing the PMID:10366599 CIB1/calmyrin nucleoplasm evidence because no HPA evidence cache was available to verify the exact staining call.
- The CIB family does not form a reusable module: the paralogs share EF-hand metal binding and an integrin-tail activity in vitro, while CIB1, CIB2 and CIB3 have diverged into different signaling or sensory contexts.
