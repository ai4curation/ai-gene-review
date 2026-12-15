# Human ETFBKMT (METTL20)

## Substrate and compartment

Rhein et al. detected less ETFB methylation after METTL20 suppression in human 143B cells and more trimethylation after tagged METTL20 expression in HEK293T cells. Their numbering (Lys199 and Lys202) refers to mature ETFB after initiator methionine removal. Małecki et al. identified the same sites as Lys200 and Lys203 in the encoded sequence and demonstrated methyl transfer from recombinant METTL20. Both sets of numbers refer to the substrate. ETFB is the beta subunit of the soluble matrix electron carrier ETF. The targeting sequence, association with mitochondria, and reaction with mitochondrial ETF support matrix activity. Rhein et al. explicitly describe the enzyme's matrix localization as likely. [Rhein et al., PMID:25023281](https://pmc.ncbi.nlm.nih.gov/articles/PMC4148887/) · [Małecki et al., PMID:25416781](https://pmc.ncbi.nlm.nih.gov/articles/PMC4281744/)

Morgenstern et al., Table S1A row 350, identifies Q8IXQ9 as protein group 7943. Subtractive proteomics calls it Class 1. Table S1B row 316 lists Q8IXQ9 / ETFBKMT among the 1,134 mitochondrial genes. These data resolve the organelle. [PMID:34800366, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

Cloutier et al., Table S1 row 81, reports METTL20 bait and HSPD1 prey (NP_002147.2) with 54 unique peptide matches. Figure 4 shows granular cytoplasmic staining. Affinity purification establishes association with HSPD1. It leaves open whether the proteins bind directly or form a stable functional assembly. Rhein et al. found weaker evidence for the HSP60 association than for ETF and detected no HSP60 methylation when METTL20 expression was suppressed or increased. [PMID:23349634, Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC3547847.1/pgen.1003210.s008.xls) · [PMID:25023281](https://pmc.ncbi.nlm.nih.gov/articles/PMC4148887/)

## Effect on electron transfer

Methylated ETF received fewer electrons from medium-chain acyl-CoA dehydrogenase and glutaryl-CoA dehydrogenase in a reconstituted assay. Only the former donor directly tests the fatty acid oxidation connection. In Mettl20-null mice mitochondrial ETF activity increased, and ketogenic feeding increased oxygen consumption relative to controls. Acute METTL20 suppression in permeabilized mouse C2C12 cells instead reduced oxygen consumption on palmitoylcarnitine. These experiments measure different endpoints. The direction of human whole-cell fatty acid oxidation cannot be read directly from the purified ETF assay. [PMID:25416781](https://pmc.ncbi.nlm.nih.gov/articles/PMC4281744/) · [PMID:29352221](https://pmc.ncbi.nlm.nih.gov/articles/PMC5775328/) · [PMID:25023281](https://pmc.ncbi.nlm.nih.gov/articles/PMC4148887/)

## Family and alignment

The PANTHER 19.0 human protein-match record places Q8IXQ9 in PTHR43648:SF1, together with mouse Q80ZM3 and E. coli K-12 PrmA (P0A8T1). E. coli genetics links PrmA to L11 methylation. A Thermus thermophilus structure places L11 Lys39 at the PrmA active site. The conserved chemical reaction is methylation of a protein lysine. Substrate preference varies across the family. A published bacterial METTL20 homolog also accepts both ETF beta and ribosomal protein L7/L12. [PMID:7715456](https://pubmed.ncbi.nlm.nih.gov/7715456/) · [PMID:17215866](https://pubmed.ncbi.nlm.nih.gov/17215866/) · [PMID:26929405](https://pubmed.ncbi.nlm.nih.gov/26929405/)

Human ETFBKMT Asp188 lies in motif Post II. The D188N and D188G variants lost detectable ETFB methylation activity in vitro. In the PTHR43648 release 19.0 alignment, column 227 maps human Asp188 (AN17, Q8IXQ9) to mouse Asp181 (AN22, Q80ZM3). The ungapped LGDMFY sequence around the aspartate occurs once in each full-length protein. This comparison anchors the experimentally tested site in mammalian ETFBKMT. It does not predict the identity of the protein substrate in other lineages. [PMID:29352221, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5775328/)

Manual literature review used the original studies, their supplementary tables and Reactome reaction R-HSA-8931858. Falcon and the Perplexity fallback were unavailable.

The mouse ortholog Q80ZM3 carries experimental IMP annotations to GO:0016279 and GO:0031999 from PMID:25023281. Its beta-oxidation annotation cites the acute knockdown study. The independent knockout study (PMID:29352221) and the reconstituted human ETF assay (PMID:25416781) provide the evidence for an inhibitory effect under particular conditions. [Mouse QuickGO annotations](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=Q80ZM3)

Ishihama et al., Table S2 row 893, identifies PRMA_ECOLI (P28637) in the E. coli cytosolic fraction. EcoCyc cites this experiment for the cytosol IDA on P0A8T1. Arabidopsis AtPrmA (AT5G53920), elsewhere in SF1, modifies L11 in both plastids and mitochondria. [PMID:18304323, Table S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls) · [PMID:26116422](https://pubmed.ncbi.nlm.nih.gov/26116422/)

### Cytosol gain at PTN000431010

The PANTHER 19.0 source tree for PTHR43648 splits AN66 (PTN000431010) into the NEIMB leaf AN67 (PTN002884092, Neisseria Q9JXW2) and the nine-leaf AN68. AN68 contains the NEMVE leaf AN74 (PTN001051910, A7T3E4) below the horizontal-transfer node AN73. The release leaf label is `AN74:NEMVE|EnsemblGenome=NEMVEDRAFT_v1g144255|UniProtKB=A7T3E4;`. The other eight leaves of AN68 have bacterial species codes. A second Nematostella protein, A7TBV6, is AN60 (PTN002824341) under the Eumetazoa node AN3 (PTN008683562). The immediate branch labels in the derived tree summary stop before AN74. The underlying release file is `Tree_MSF/PTHR43648.tree`. [PANTHER release bundle](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz) · [A7T3E4](https://www.uniprot.org/uniprotkb/A7T3E4/entry) · [A7TBV6](https://www.uniprot.org/uniprotkb/A7TBV6/entry)

The cytosol annotation on A7T3E4 is an IBA from PTN000431010 with E. coli PrmA as the seed. UniProt lists no experimentally determined compartment for A7T3E4. The proteomics evidence supports bacterial PrmA localization, while the compartment of A7T3E4 remains uncertain. [QuickGO annotation for A7T3E4](https://www.ebi.ac.uk/QuickGO/annotations?geneProductId=A7T3E4&goId=GO:0005829)

### Trimethylation process

An exact-term QuickGO query on human GO:0018023 returned nine annotations. Human CSKMT (IDA, PMID:28391595), ATPSCKMT (IMP, PMID:30530489) and VCPKMT (IDA, PMID:22948820) provide enzyme-side precedents. Human METTL20 also performs the modification itself. Rhein et al. measured increased trimethylation of ETFB when tagged METTL20 was expressed in human cells. [QuickGO exact-term results](https://www.ebi.ac.uk/QuickGO/services/annotation/search?goId=GO%3A0018023&goUsage=exact&taxonId=9606&taxonUsage=exact&limit=200) · [PMID:25023281](https://pubmed.ncbi.nlm.nih.gov/25023281/)
