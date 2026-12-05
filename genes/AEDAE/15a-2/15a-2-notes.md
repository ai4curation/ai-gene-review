# 15a-2 notes

- `just fetch-gene AEDAE P19425 --alias 15a-2` seeded four GOA rows for vitelline membrane protein 15a-2. The seeded PMID:2394318 cache is abstract-only but directly states the purified ovarian TMOF decapeptide, inhibition of midgut proteolytic-enzyme biosynthesis, and receptor-specific binding to midgut epithelial cells.
- Deep-research provider output was not generated in this runtime; Falcon and Perplexity were unavailable during the VectorBase session, so this review uses the cached primary TMOF paper and the reviewed UniProt record as manual research notes.
- The `GO:0004867` row appears to be a label-level overread: Borovsky et al. described TMOF as "modulating trypsin-like enzyme biosynthesis" and found midgut receptor binding [PMID:2394318], not direct inhibition of serine endopeptidase catalytic activity. The replacement is `GO:0005179` hormone activity.
- The extracellular and oocyte-development rows are kept. UniProt curates the mature TMOF peptide as secreted from ovary into hemolymph, and the PMID:2394318 abstract describes the factor as a peptide purified from ovaries that inhibits egg development in mosquitoes.
- The UniProt record has no PANTHER family cross-reference, so the zero-IBA state reflects a family-classification gap rather than a PAINT family that would have propagated to Aedes if the taxon were present.
