# SUMO4 SUMO family review notes

- Family: PANTHER:PTHR10562, SMALL UBIQUITIN-RELATED MODIFIER.
- Deep research: `deep-research-falcon` was attempted, but the Falcon provider was unavailable and the Perplexity fallback was not configured in this environment; this review therefore used the GOA seed rows, the cached PubMed records, Reactome event caches, UniProt, and the generated PAINT phylogenetic summaries.
- PAINT: `just paint-losses` reported no IRD or IKR losses for this entry; `just phylo` placed the conserved nucleus, protein tag activity, protein sumoylation, and ubiquitin-like protein ligase binding IBA rows at PANTHER:PTN000059492, the PTHR10562 eukaryotic root.
- The generic `GO:0005515` rows were removed under the local protein-binding policy while keeping their individual GOA rows and WITH/FROM entries distinct.
- Pro-90 dispute: PMID:16198310 reports that SUMO4 Pro-90 blocks maturation to the active di-glycine form and prevents covalent isopeptide-bond formation, while the earlier SUMO4 conjugation rows come from PMID:15247916, PMID:16236267 and PMID:18708028; the protein-tag rows were left UNDECIDED rather than treated as settled core function.
- High-level biological-process rows driven by individual SUMOylated transcription-factor or channel substrates were kept non-core or marked over-annotated so the review centers the direct SUMO tag chemistry when that direct activity is supported.
