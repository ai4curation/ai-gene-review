# Aedes aegypti APY

VectorBase mosquito review. The accession P50635 (Aed a 1) and the locus AAEL006347 identify the salivary apyrase. I checked the primary literature manually after the Perplexity research provider was unavailable.

## Substrates, product and compartment

Ribeiro et al. detected ATP and ADP hydrolysis in female salivary glands, established a divalent cation requirement and detected the secreted activity outside the animal. These observations identify a catalytic cofactor requirement without selecting the physiological metal ion. [PMID:6094095](https://pubmed.ncbi.nlm.nih.gov/6094095/)

Champagne et al. matched peptides from the purified native enzyme to the cloned gene. In the Results on p. 695 and Fig. 1, ATP gave transient ADP and accumulating AMP. The authors also report that AMP supplied alone gave no detectable adenosine. APY therefore retains the nucleotide-binding fold while differing in bond specificity from classical ecto-5′-nucleotidases. Its sequence also lacks their C-terminal hydrophobic anchor. The abstract is cached locally. The full-text result on AMP is recorded separately in the review. [Champagne et al., pp. 694–698](https://doi.org/10.1073/pnas.92.3.694) [Full-text copy](https://www.researchgate.net/publication/15353263_The_salivary_gland-specific_apyrase_of_the_mosquito_Aedes_aegypti_is_a_member_of_the_5%27-nucleotidase_family)

Sun et al. measured ATP and ADP kinetics for the identified gene product and observed inhibition of human platelet aggregation. The NEW IDA row uses GO:1900047 for the effect on hemostasis. The specific cross-organism term GO:0035893 is obsolete, and GO:0044477 specifies venom-mediated activity. The assay establishes platelet inhibition by salivary APY. [PMID:16702045](https://pubmed.ncbi.nlm.nih.gov/16702045/) [GO:0035893](https://www.ebi.ac.uk/QuickGO/term/GO:0035893)

The IDA extracellular-region row cites the proteomic saliva survey. Its abstract does not name individual antigens. The protein-level female saliva annotation in the reviewed P50635 entry cites the same paper, and the native enzyme studies independently establish secretion. Both the original IDA and IEA extracellular rows are retained. [PMID:17913537](https://pubmed.ncbi.nlm.nih.gov/17913537/) [UniProt P50635](https://www.uniprot.org/uniprotkb/P50635/entry)

## Candidate PAINT request

P50635 belongs to PTHR11575:SF32. Its eleven downloaded annotations include three TreeGrafter IEAs via PTN000171603 and no IBA. The cached PTHR11575 PAINT table has an IBD for extracellular region (GO:0005576) at PTN000171520. One supporting protein is the Anopheles SF32 member Q5TVM9. QuickGO shows that Q5TVM9 receives IBAs for plasma membrane, 5′-nucleotidase activity and AMP catabolism from PTN000903092. Those three transfers would conflict with direct biochemical evidence for Aedes APY. The fly-specific IRD entries in the family table do not establish a loss on the mosquito branch.

If Aedes enters PAINT coverage, check whether P50635 inherits the extracellular-region IBD and examine the boundary for the three PTN000903092 terms before extending them to this member. The Aedes substrate and location results justify a branch review. They do not establish that every protein in SF32 has the same specificity. [PTHR11575 PAINT evidence](../../../interpro/panther/PTHR11575/PTHR11575-paint.tsv) [Anopheles comparator annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q5TVM9)
