# BST1 review notes

## 2026-12-12

- Provider deep research was not available in this checkout: the Perplexity-lite wrapper exited before writing `BST1-deep-research-perplexity-lite.md` because only the `claude_code` provider was available. I therefore did a manual review from cached GOA rows, UniProt, the PTHR10912 PAINT slice and the available PubMed/Reactome records.
- Core catalytic role: PMID:7805847 directly reports that purified soluble human BST1 has both ADP-ribosyl cyclase and cADPR hydrolase activities, and PMID:11866528 shows the human BST1 extracellular domain in substrate-analog complexes that explain substrate binding and the common cyclase-family catalytic scheme.
- Membrane topology: BST1 is GPI-anchored at the cell membrane. This supports plasma-membrane rows directly and supports the PANTHER plasma-membrane IBA for the human BST1 branch even though the root PAINT node is too broad for the whole eumetazoan family.
- CD157 receptor-like role: the cached PMID:15328157 abstract supports human neutrophil CD157 at the surface and uropod, cytoskeletal reorganization, Ca2+ modulation, beta2-integrin cross-talk, extracellular-matrix adhesion and fMLP-induced chemotaxis. I kept those as non-core outputs of the GPI-anchored CD157 receptor context.
- The Reactome `GPLD1 hydrolyses GPI-anchors from proteins` event is generic to GPI-anchored proteins and does not show BST1 executing its function in the extracellular region, so the `GO:0005576` TAS row was marked over-annotated.
