# PAK4 curation notes

- Reviewed PAK4 as the PANTHER PTHR45832 group-II PAK4 branch, together with PAK5 and PAK6.
- The automated Falcon/Perplexity deep-research route was unavailable in this checkout, so manual curation used the cached GOA references, the Swiss-Prot record, Reactome entries and the existing PTHR45832 PAINT review.
- Bare `GO:0005515` protein-binding rows were kept as separate GOA rows with their original WITH/FROM partners and removed by the repository protein-binding policy rather than collapsed.
- The root PAINT `GO:0004674` and `GO:0005737` assertions at `PTN000684825` remain sound for PAK4, while the `PTN000685129` starvation-response assertion was left undecided after the generated PANTHER tree extract confirmed that PAK4 falls below that seed MRCA.
- PAK4-specific direct evidence supports cytoplasmic kinase signaling, integrin-linked cell migration, and the kinase-independent PAK4-RhoU scaffold that stabilizes RhoU and promotes focal adhesion turnover.
- HPA/HDA cell-junction, adherens-junction, focal-adhesion and E-cadherin-derived rows were left `UNDECIDED` where the cached primary text or GO_REF did not expose a PAK4-specific image or table row.
- PAK4 was identified as an activated Cdc42Hs effector that links CDC42 to PAK4-dependent actin reorganization [source: PMID:9822598 "Importantly, the reorganization of the actin cytoskeleton is dependent on PAK4 kinase activity and on its interaction with Cdc42Hs"].
- PAK4 has a kinase-independent adhesion role through RhoU stabilization [source: PMID:26598620 "PAK4 protects RhoU from ubiquitination in a kinase-independent manner"].
- PAK4 directly interacts with the integrin beta5 cytoplasmic domain and supports vitronectin/alpha-v-beta-5-dependent carcinoma cell motility [source: PMID:12356872 "PAK4 directly interacts with an integrin intracellular domain and regulates carcinoma cell motility in an integrin-specific manner"].
