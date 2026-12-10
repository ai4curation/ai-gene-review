# ICAM4 review notes

## 2026-12-08 codex review

Deep research with Falcon and the Perplexity fallback was attempted but unavailable in this environment (`Provider 'falcon' not available. Available: claude_code`; `Provider 'perplexity' not available. Available: claude_code`). I completed the review from the cached UniProt and GOA records, PANTHER/PAINT for PTHR13771, Reactome event summaries, and the cached primary papers referenced by GOA.

ICAM4 encodes the erythroid Landsteiner-Wiener blood-group glycoprotein, a compact type I member of the ICAM family. Its extracellular Ig-like domains bind several platelet and leukocyte integrins, including alphaIIb/beta3 and CD11c/CD18, to mediate heterotypic adhesion of erythrocytes to platelets and macrophages.

The review keeps the conserved extracellular/plasma-membrane integrin-ligand ICAM activity as core, removes only the bare `GO:0005515` protein-binding rows, keeps direct pathogen or cell-type contexts as non-core where the cached papers support a direct ICAM activity, and leaves high-throughput proteomics or uncached mouse-transfer rows undecided rather than over-reading table entries that are not present in the cache.
