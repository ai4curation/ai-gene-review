# ICAM2 review notes

## 2026-12-08 codex review

Deep research with Falcon and the Perplexity fallback was attempted but unavailable in this environment (`Provider 'falcon' not available. Available: claude_code`; `Provider 'perplexity' not available. Available: claude_code`). I completed the review from the cached UniProt and GOA records, PANTHER/PAINT for PTHR13771, Reactome event summaries, and the cached primary papers referenced by GOA.

ICAM2 encodes a constitutive type I immunoglobulin-superfamily adhesion molecule on endothelium and leukocytes. It presents extracellular Ig-like domains at the plasma membrane that bind LFA-1 and DC-SIGN, supporting resting leukocyte adhesion and dendritic-cell trafficking across vascular endothelium.

The review keeps the conserved extracellular/plasma-membrane integrin-ligand ICAM activity as core, removes only the bare `GO:0005515` protein-binding rows, keeps direct pathogen or cell-type contexts as non-core where the cached papers support a direct ICAM activity, and leaves high-throughput proteomics or uncached mouse-transfer rows undecided rather than over-reading table entries that are not present in the cache.
