# PAK6 curation notes

- Reviewed PAK6 as the PANTHER PTHR45832 group-II PAK6 branch, together with PAK4 and PAK5.
- The automated Falcon/Perplexity deep-research route was unavailable in this checkout, so manual curation used the cached GOA references, the Swiss-Prot record, Reactome entries and the existing PTHR45832 PAINT review.
- Bare `GO:0005515` protein-binding rows were kept as separate GOA rows with their original WITH/FROM partners and removed by the repository protein-binding policy rather than collapsed.
- PAK6-specific Swiss-Prot curation supports serine/threonine kinase activity, cytoplasmic/nuclear localization and phosphorylation of the androgen-receptor DNA-binding domain in transcriptional regulation.
- The `PTN000685129` starvation-response IBA was left undecided after the generated PANTHER tree extract confirmed that PAK6 falls below that seed MRCA; the PAK6 MAPK-cascade IBA was kept as an inherited group-II PAK PAINT assertion from `PTN001969365` while PAK6-specific cached evidence only shows activation of PAK6 by MAP2K6.
- HPA fibrillar-center/nucleoplasm, mouse postsynaptic-density and E-cadherin-derived cadherin-binding rows were left undecided where no PAK6-specific row-level evidence was present in the cached text.
- PAK6 inhibits androgen-receptor signaling by a kinase-dependent mechanism [source: PMID:14573606 "We show that PAK6 kinase activity is required for effective PAK6-induced repression of AR signaling"].
- PAK6 knockdown sensitizes PC3 and DU145 prostate cancer cells to radiation-induced apoptosis and lowers BAD Ser112 phosphorylation [source: PMID:20054820 "Inhibition of PAK6 caused a decrease in Ser(112) phosphorylation of BAD, a proapoptotic member of the Bcl-2 family"].
