# PfIspE curation notes

## Localization

GeneDB cites Zuegge et al. for apicoplast localization. The available abstract describes a targeting predictor and reports its application to chromosomes 2 and 3. PF3D7_0503100 lies on chromosome 5. The abstract leaves the basis of the gene-specific IDA assignment unresolved. [Targeting study](https://pubmed.ncbi.nlm.nih.gov/11738814/)

Boucher et al. measured the apicoplast proteome in Dd2-derived parasites and reported protein abundances against 3D7 identifiers. In S1 Table, ProteinAbundances row 14, PF3D7_0503100.1 was detected in four apicoplast replicates and zero ER controls. Cells A14 and C14–D14 give the protein identifier and replicate counts. The BioIDApicoplastProteome sheet also includes it at row 14. This supports the organelle assignment without resolving a subcompartment. The downloadable workbook has SHA256 dd1a9fd34f4a4f5efa3884aadd64336560c77ff298bca2a55c3b44b8ea684c05. [Boucher et al., 2018 (PMID:30212465)](https://doi.org/10.1371/journal.pbio.2005895) · [S1 Table](https://doi.org/10.1371/journal.pbio.2005895.s009)

## PAINT and the MEP module

The module represents Q8I470 in the CDP-ME kinase reaction between IspD and IspF. The catalytic IBA already reaches the parasite in subfamily SF2. Its E. coli experimental seed P62615 has the same substrate specificity. The family's L-threonine kinase branch lies in SF1. A candidate curator request is to capture the parasite enzyme paper for GO:0050515 and assess whether that experimental evidence should join the existing PAINT seed. The current placement covers the parasite activity. [MEP module](../../../modules/mep_isoprenoid_precursor_biosynthesis.yaml) · [PANTHER family review](../../../interpro/panther/PTHR43527/PTHR43527-review.yaml) · [Parasite enzyme paper](https://pubmed.ncbi.nlm.nih.gov/39524657/)

The Hall et al. genome paper covers chromosome 5 and assigns GO terms by sequence analysis. The cached abstract does not identify IspE, a specific donor or the MEP branch. The particular pathway can be attributed to PfIspE separately on the strength of its characterized reaction. [Chromosome sequence](https://pubmed.ncbi.nlm.nih.gov/12368867/) · [Parasite enzyme evidence](IspE-deep-research-manual.md)
