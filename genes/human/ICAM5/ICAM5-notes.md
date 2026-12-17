# ICAM5 review notes

## 2026-12-08 codex review

Deep research with Falcon and the Perplexity fallback was attempted but unavailable in this environment (`Provider 'falcon' not available. Available: claude_code`; `Provider 'perplexity' not available. Available: claude_code`). I completed the review from the cached UniProt and GOA records, PANTHER/PAINT for PTHR13771, Reactome event summaries, and the cached primary papers referenced by GOA.

ICAM5 encodes telencephalin, a neuronal type I immunoglobulin-superfamily adhesion molecule concentrated on dendritic plasma membranes. Human ICAM5 binds LFA-1 on leukocytes and can form homophilic ICAM5 interactions that promote neurite and dendritic outgrowth, linking neuronal adhesion with neuron-leukocyte contacts.

The review keeps the conserved extracellular/plasma-membrane integrin-ligand ICAM activity as core and includes MMP-mediated soluble ICAM5 release as part of the spine-maturation mechanism, as PMID:23897576 reports that ICAM-5 is cleaved by MMP-2/-9/-3/-7 and summarizes soluble sICAM-5 beta-1-integrin binding. It removes only the bare `GO:0005515` protein-binding rows, keeps direct pathogen or cell-type contexts as non-core where the cached papers support a direct ICAM activity, and keeps the mouse-transferred synaptic or uropod localization rows only as non-core specializations rather than primary human ICAM5 functions.
