# SARM1 review notes

## 2026-12-11

Deep-research generation was not available in this child worktree: the `claude-code` provider was not logged in, and the attempted `perplexity` recipe still routed through the unavailable `claude-code` provider. I proceeded with the Swiss-Prot record, GOA rows, the fetched publication cache, PANTHER 19.0 phylogeny and Reactome event cache.

SARM1 is a one-gene human slice of PTHR22998. The family-wide PAINT MF/BP rows are the conserved TIR-domain NADase and NAD+ catabolic process: human SARM1 is an experimental seed for both, and PMID:28334607 directly shows that the SARM1 TIR domain cleaves NAD+ into ADPR, cADPR and nicotinamide and that full-length SARM1 NADase activity is required in axons.

The core molecular function is the oligomerization-gated NAD+ nucleosidase. PMID:25908823 supports the process-level consequence, showing rapid local NAD+ loss after SARM1 TIR dimerization and conversion of consumed NAD+ to nicotinamide. PMID:31128467, PMID:31439792, PMID:31439793, PMID:32049506, PMID:32828421 and PMID:33053563 provide additional direct NADase/activity-regulation support.

Several GO rows are real but secondary. The TIR domain can cleave NADP+ in vitro (PMID:29395922), cytosolic dsDNA can bind SARM1 and activate NAD+ degradation/cell death (PMID:41138726), and SARM1 TIR can bind MYD88 and TRIF to dampen TLR signaling (PMID:26592460). I kept these as non-core rather than folding them into the axon-injury NADase core function.

The mitochondrial rows are mixed. PMID:22145856 directly supports mitochondrial localization and an N-terminal mitochondria-targeting signal, and PMID:23885119 supports a PINK1/SARM1/TRAF6 complex on depolarized outer mitochondrial membranes. The PMID:34800366 and PMID:36239430 rows are retained as non-core because independent targeted papers support a real SARM1 mitochondrial pool. Under the root-organelle policy the generic mitochondrion term is informative and should stay as mitochondrion when supported.

The three PTHR22998 localization IBDs are deeper than their evidence. Human and mouse support GO:0005739 mitochondrion, and mouse supports GO:0030425 dendrite, but both are placed at the Bilateria node rather than the Euarchontoglires SARM1 node. GO:0043025 neuronal cell body is supported only by the Drosophila Sarm leaf, so the family review proposes moving that IBD to the fly leaf and marks the human row as over-propagated.
