# Human ATMIN (ASCIZ)

## Promoter recognition and feedback

Jurado and colleagues measured DYNLL1 depletion in human cells, mouse fibroblasts and chicken cells. Chromatin immunoprecipitation localized ASCIZ to the endogenous mouse Dynll1 promoter. Figure 3A–B compares the human DYNLL1 promoter reporter in wild-type and Asciz-deficient mouse fibroblasts and tests rescue with human ASCIZ constructs. These experiments assign the transcriptional activator to a protein-coding promoter. They do not define a particular DNA recognition sequence or measure RNA polymerase II occupancy. [PMID:22167198](https://pmc.ncbi.nlm.nih.gov/articles/PMC3270970/)

The target encodes DYNLL1 (LC8). The protein binds multiple sites in the disordered activation domain of its own transcription factor. Increasing occupancy reduces transcriptional output. Clark and colleagues compared the human and fly proteins directly. In flies, loss of dASCIZ reduces expression of the orthologous light chain Cutup. Figure 4D of the Jurado study shows co-immunoprecipitation of endogenous ASCIZ and DYNLL1 in human U2OS cells. The named partner in the human IPI is P63167, DYNLL1. GO:0070840 refers to the multisubunit dynein motor, whereas GO:0045503 describes the assayed light-chain interaction. [PMID:22167198](https://pubmed.ncbi.nlm.nih.gov/22167198/), [PMID:29714690](https://pubmed.ncbi.nlm.nih.gov/29714690/), [PMID:24336747](https://pubmed.ncbi.nlm.nih.gov/24336747/)

## Location and ATM interaction

Human Protein Atlas, ATMIN (ENSG00000166454): Subcellular main location: Nuclear bodies. Reliability (IF): Supported. The atlas reports baseline immunofluorescence. Independently, McNees and colleagues found that human ASCIZ forms RAD51-containing nuclear foci after DNA methylation damage. Neither result identifies these bodies as the site of DYNLL1 transactivation. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000166454-ATMIN/subcellular), [PMID:15933716](https://pubmed.ncbi.nlm.nih.gov/15933716/)

Kanu and Behrens identified a C-terminal ATM interaction and reported stress-dependent effects. Liu and colleagues subsequently observed normal ATM substrate phosphorylation after aphidicolin in ASCIZ-deficient mouse fibroblasts and human lymphoma cells. Physical binding and a general requirement for ATM activation are different claims. [PMID:17525732](https://pubmed.ncbi.nlm.nih.gov/17525732/), [PMID:28648892](https://pmc.ncbi.nlm.nih.gov/articles/PMC5576915/)

## Alternative products

The human full-length construct used for the Figure 3 rescue is 823 residues (O43313-1). Swiss-Prot records loss of residues 1–156 in O43313-2, including the annotated first zinc finger. The engineered zinc-finger deletion in the reporter study does not establish transcriptional activity or inactivity for that natural isoform. [PMID:22167198](https://pubmed.ncbi.nlm.nih.gov/22167198/)

## Source and family checks

QuickGO, mouse Atmin (Q6P9S1), PMID:22167198: GO:0000976 IDA (UniProt), GO:0001228 IDA (ARUK-UCL), GO:0045893 IMP (UniProt), GO:0045944 IDA (ARUK-UCL). These rows locate the experimental basis of the mouse orthology transfers. The human Ensembl rows also identify ENSMUSP00000104727. GO:0045944 is an is_a descendant of both GO:0006357 and GO:0045893, and GO:0001228 is an is_a descendant of GO:0000981. [QuickGO mouse annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=UniProtKB%3AQ6P9S1)

PANTHER 19.0 maps human ATMIN to SF2 and the mouse and fly orthologs to SF1. All four human IBA rows descend from PTN000834395 at Eumetazoa. The two outlying branches (NEMVE and TRIAD) have no seeds for these terms. The fly expression experiment supplies independent evidence for positive regulation in bilaterians. It does not test cis-regulatory DNA binding on either outlying branch. The production GO-CAM index contains no O43313 activity. The two reciprocal activities are represented in the ATMIN–DYNLL1 transcriptional feedback module.

Literature search on 2026-12-20 used ASCIZ, ATMIN, DYNLL1, dASCIZ, promoter, ATM and replication stress. The primary studies above, the reviewed human and mouse entries, QuickGO donor annotations, and the Human Protein Atlas record were checked directly. Automated deep research was unavailable in the retained offline runtime.

## RAD51 recruitment after methylating damage

McNees et al. found RAD51 and single-stranded DNA in methylation-induced ASCIZ foci in human U2OS cells (Fig. 1). Loss of ASCIZ impaired RAD51 focus formation after methylating damage and increased cell death. Recruitment did not require damage when the ASCIZ core domain was expressed separately (Fig. 6). This is positive evidence of participation in the assembly of lesion-specific foci. The depletion phenotype alone would not identify that role. Neither direct binding between the two proteins nor assembly of a strand-exchange filament was demonstrated. [Primary study, PMID:15933716](https://pmc.ncbi.nlm.nih.gov/articles/PMC1173145/)

GO:0000730 (DNA recombinase assembly) requires oligomerization on single-stranded DNA. Colocalization in an ssDNA-containing focus does not measure that step. GO:0090735 (DNA repair complex assembly) requires assembly of a repair complex; microscopy and the survival assay do not establish a molecular complex or its repair reaction. GO:1990166 specifies a double-strand break. ATMIN depletion spared irradiation-induced RAD51 foci, and methylation-induced foci formed during G1. QuickGO exact-term comparisons on 2026-12-20 found eight human MDC1 IDAs to GO:1990166, including PMID:16377563, and none for human ATMIN or BRCA2. MDC1 provides a comparator for break-specific recruitment. The founding ATMIN phenotype is recorded in the gene summary and knowledge gaps; none of those three process terms captures the measured recruitment without an additional assumption.

QuickGO exact-term checks for human GO:0006974 returned RAD51 IDAs and a USP10 IMP, and zero rows for ATMIN. The response term describes the measured change in RAD51 localization; the ATMIN core concentrates RAD51 and depletion selectively impairs this response after methylation. GO:0006307, DNA alkylation repair, would assign a repair step that the experiments did not measure. [source: PMID:15933716 "an ASCIZ core domain can concentrate Rad51 in focus-like structures independently of DNA damage."]
