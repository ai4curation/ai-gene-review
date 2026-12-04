# SUMO1P1 SUMO family review notes

- Family: PANTHER:PTHR10562, SMALL UBIQUITIN-RELATED MODIFIER.
- Deep research: `deep-research-falcon` was attempted, but the Falcon provider was unavailable and the Perplexity fallback was not configured in this environment; this review therefore used the GOA seed rows, the cached PubMed records, Reactome event caches, UniProt, and the generated PAINT phylogenetic summaries.
- PAINT: `just paint-losses` reported no IRD or IKR losses for this entry; `just phylo` placed the conserved nucleus, protein tag activity, protein sumoylation, and ubiquitin-like protein ligase binding IBA rows at PANTHER:PTN000059492, the PTHR10562 eukaryotic root.
- The generic `GO:0005515` rows were removed under the local protein-binding policy while keeping their individual GOA rows and WITH/FROM entries distinct.
- High-level biological-process rows driven by individual SUMOylated transcription-factor or channel substrates were kept non-core or marked over-annotated so the review centers the direct SUMO tag chemistry.
