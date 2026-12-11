# ICAM1 review notes

## 2026-12-08 codex review

Deep research with Falcon and the Perplexity fallback was attempted but unavailable in this environment (`Provider 'falcon' not available. Available: claude_code`; `Provider 'perplexity' not available. Available: claude_code`). I completed the review from the cached UniProt and GOA records, PANTHER/PAINT for PTHR13771, Reactome event summaries, and the cached primary papers referenced by GOA.

ICAM1 encodes CD54, an inducible type I immunoglobulin-superfamily adhesion molecule on endothelial, epithelial and immune cells. Its extracellular domains bind leukocyte beta2 integrins such as LFA-1 and Mac-1 at the plasma membrane to support leukocyte adhesion, transmigration and immune-cell contacts, and the same surface protein is exploited as a receptor by major-group rhinoviruses and several other pathogens.

The review keeps the conserved extracellular/plasma-membrane integrin-ligand ICAM activity as core, removes only the bare `GO:0005515` protein-binding rows, keeps direct pathogen or cell-type contexts as non-core where the cached papers support a direct ICAM activity, and leaves high-throughput proteomics or uncached mouse-transfer rows undecided rather than over-reading table entries that are not present in the cache.
