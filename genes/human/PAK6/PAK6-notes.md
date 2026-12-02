# PAK6 curation notes

- Reviewed PAK6 as the PANTHER PTHR45832 group-II PAK6 branch, together with PAK4 and PAK5.
- The automated Falcon/Perplexity deep-research route was unavailable in this checkout, so manual curation used the cached GOA references, the Swiss-Prot record, Reactome entries and the existing PTHR45832 PAINT review.
- Bare `GO:0005515` protein-binding rows were kept as separate GOA rows with their original WITH/FROM partners and removed by the repository protein-binding policy rather than collapsed.
- PAK6-specific Swiss-Prot curation supports serine/threonine kinase activity, cytoplasmic/nuclear localization and phosphorylation of the androgen-receptor DNA-binding domain in transcriptional regulation.
- The `PTN000685129` starvation-response IBA was marked as a fungal/amoebozoan over-propagation; the PAK6 MAPK-cascade IBA was left undecided because the cached evidence supports activation of PAK6 by MAP2K6, not regulation of a MAPK cascade by PAK6 itself.
- HPA fibrillar-center/nucleoplasm, mouse postsynaptic-density and E-cadherin-derived cadherin-binding rows were left undecided where no PAK6-specific row-level evidence was present in the cached text.
