# PAK5 curation notes

- Reviewed PAK5 as the PANTHER PTHR45832 group-II PAK5 branch, together with PAK4 and PAK6.
- The automated Falcon/Perplexity deep-research route was unavailable in this checkout, so manual curation used the cached GOA references, the Swiss-Prot record, Reactome entries and the existing PTHR45832 PAINT review.
- Bare `GO:0005515` protein-binding rows were kept as separate GOA rows with their original WITH/FROM partners and removed by the repository protein-binding policy rather than collapsed.
- PAK5 is a group-II serine/threonine kinase that acts in cytoplasmic RHO-effector events and shuttles to mitochondrial and nuclear pools; the HPA nucleoplasm and nuclear-membrane rows were left undecided because the cached evidence supports nucleus in general but not those subcompartments.
- The root PAINT kinase, cytoplasm and intracellular-signal-transduction assertions were kept, while the `PTN000685129` starvation-response assertion was marked as a fungal/amoebozoan over-propagation.
- The mouse-ortholog synapse transfer was left undecided pending the source paper for human PAK5 or a well-supported ortholog-specific neuronal localization.
