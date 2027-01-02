# IDH3G curation notes

## 2026-12-10

Deep-research generation was not available in this checkout: the only configured
provider was `claude_code`, so the review was assembled manually from the cached
UniProt record, GOA rows, PAINT/phylo summaries, Reactome records, and primary
papers.

IDH3G is the gamma regulatory subunit of the mitochondrial NAD-IDH complex.
The full enzyme contains two IDH3A alpha subunits, one IDH3B beta subunit, and
one IDH3G gamma subunit per heterotetramer; two heterotetramers form the
heterooctamer [PMID:14555658; PMID:33349631]. IDH3G pairs with IDH3A in the
alpha-gamma heterodimer and carries the citrate/ADP/Mg allosteric site that
activates the holoenzyme [PMID:28098230]. Ma et al. concluded that IDH3G, not
IDH3B, is the allosteric subunit required for activation [PMID:28139779].

This split explains the PAINT pattern in PTHR11835. IDH3A keeps direct
`enables GO:0004449` activity, while the PTN000931379 IRD blocks that direct
activity from the metazoan regulatory branch containing IDH3G. The old ISS and
TAS `enables GO:0004449` rows on IDH3G therefore over-assign alpha-subunit
catalysis to a regulatory subunit and were marked over-annotated, while IDH3G
itself still contributes to GO:0004449 because gamma-Asp215 and gamma-Arg97,
Asp254 and Arg136 in P51553 numbering, are part of the shared active site
[PMID:16737955; PMID:14555658]. The TCA-cycle and isocitrate-process rows were
kept because IDH3G directly regulates the IDH3 reaction.

The 2025 X-linked retinitis pigmentosa paper is cached only as an abstract, but
the abstract itself states that IDH3G encodes the mitochondrial IDH3 gamma
subunit expressed in photoreceptor inner segments [PMID:40119724]. The
photoreceptor-inner-segment rows were therefore kept as non-core, tissue-specific
locations.
