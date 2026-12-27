# Human ERG28

## Cholesterol synthesis and binding partners

Capell-Hattam et al. measured de novo sterol synthesis in three ERG28-null Huh7 cell lines. Radiolabeled precursor incorporation fell by 60–75% and recovered on re-expression of ERG28. In HEK293T cells the split-luciferase assay detected ERG28 self-association and contacts with the cholesterol synthesis enzymes NSDHL and MSMO1 (SC4MOL). These results support a structural contribution to cholesterol synthesis. The assay tested the partners separately. Simultaneous assembly of a human ternary complex remains an inference. Inhibitor and tracer experiments placed the main flux defect between HMG-CoA reductase and squalene monooxygenase and gave a different profile from the one expected for an isolated C4-demethylation block. The same paper detected no EBP–ERG28 interaction in its assay, despite the binary interactome result. [Human ERG28 study, Figs. 3–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9730225/)

The HuRI and BioPlex screens provide individual partners. The UniProt interaction section records the partner accessions and isoforms independently of the GO rows. The filtered BioPlex 3.0 HEK293T network lists SCN3B (Q9NY72) and C14orf1 (ERG28, Q9UKR5) as an interacting pair (pInt 0.869434359133769). [Huttlin et al., HEK293T interaction table](https://bioplex.hms.harvard.edu/data/BioPlex_293T_Network_10K_Dec_2019.tsv) For MSMO1, an independently confirmed enzyme partner in the same pathway, the binding observation has a functional interpretation. For the other screen-only pairs, physical association alone does not identify the proteins that ERG28 organizes for cholesterol synthesis. [HuRI](https://pubmed.ncbi.nlm.nih.gov/32296183/) · [BioPlex](https://pubmed.ncbi.nlm.nih.gov/33961781/) · [Human UniProt record](https://www.uniprot.org/uniprotkb/Q9UKR5/entry)

## Localization

The human sequence contains four predicted transmembrane helices. Figure 19 of the C14orf1 localization study shows N-terminal GFP-tagged human C14orf1 colocalizing with ER-Tracker in HeLa cells. This image of an expressed fusion corroborates the localization inferred from sequence and orthologs. The source is Zrinka Marijanovic’s 2002 TUM dissertation, *Cellular requirements for cholesterol and identification of genes involved in cholesterol biosynthesis and homeostasis*, Figure 19 (mediaTUM 603307). The independent yeast membrane fractionation and ER localization experiments agree with the human ER membrane assignment. [Human microscopy, Fig. 19](https://mediatum.ub.tum.de/doc/603307/603307.pdf#page=44) · [Human sequence](https://www.uniprot.org/uniprotkb/Q9UKR5/entry) · [Yeast study](https://pubmed.ncbi.nlm.nih.gov/12119386/)

LIFEdb curated transport vesicle localization from imaging an expressed fusion. I traced the human cDNA AL136658 (DKFZp564H0664) to the secretory-pathway screen. The paper identifies an ER retrieval motif in AL136658. I could not verify a vesicle marker or the original clone-specific LIFEdb images. Whether the puncta establish residence of human ERG28 in transport vesicles remains open. [Clone](https://www.ncbi.nlm.nih.gov/nuccore/AL136658) · [Secretory-pathway screen](https://pmc.ncbi.nlm.nih.gov/articles/PMC524419/) · [LIFEdb curation protocol](https://geneontology.org/GO_REF/0000054)

## PAINT evidence

Arabidopsis At1g10030 and budding-yeast Erg28 lie on opposite sides of the eukaryotic root of PTHR15451. Both are orthologs of human ERG28 in release 19.0. In Arabidopsis, ERG28-GFP localized to the ER and tagged ERG28 pulled down the sterol enzymes SMO1, CSD and SKR. In yeast, a purified complex contained Erg25, Erg26, Erg27 and Erg28. The family tree supports ER association and an adaptor function beyond the species tested, with different client proteins possible. In the sterol-auxotrophic nematode, ERG-28 promotes SLO-1 trafficking. Expression of human C14orf1 partially rescued a worm movement phenotype, while a native human BK-channel trafficking role remains untested in that study. [Plant localization and binding](https://pmc.ncbi.nlm.nih.gov/articles/PMC3903993/) · [Yeast complex isolation](https://pubmed.ncbi.nlm.nih.gov/12119386/) · [Worm genetics and human transgene](https://elifesciences.org/articles/24733)

Falcon and Perplexity were unavailable. This review draws on the primary publications, the UniProt record and the PANTHER tree.

## Fungal localization and PANTHER membership

Table S4, row 459 (YER044C, ERG28), records ER in each localization column: SWAT GFP, mCherry, seamless GFP and the comparator C-terminal GFP library. The SWAT, mCherry and seamless GFP columns report the Yofe study; the C-terminal GFP result is shown there for comparison. [Yofe et al., Supplementary Table 4](https://pmc-oa-opendata.s3.amazonaws.com/PMC4869835.1/NIHMS67076-supplement-Table_S4.xlsx)

The release 19.0 tree identifies the following leaves in the three smaller subfamilies. The reviewed-protein entries CSV lists SF19 members. For these other subfamilies, the leaf accessions map to their species and persistent nodes in the PTHR15451 tree and to their subfamilies in the release classification. [PANTHER 19.0 TreeGrafter bundle](https://data.pantherdb.org/ftp/downloads/TreeGrafter/PANTHER19.0_data.tar.gz)

- SF20, Setaria italica — K3ZLS8 (PTN004476723), K3ZMX7 (PTN008355633), K3ZNY6 (PTN008355634).
- SF20, Zea mays — A0A096SC10 (PTN002693328), A0A1D6MR14 (PTN002693331), A0A1D6MR33 (PTN002693330), A0A804N2A0 (PTN009025185), K7UCX2 (PTN009025186).
- SF24, Brachypodium distachyon — I1IBC5 (PTN001810203).
- SF24, Hordeum vulgare subsp. vulgare — F2DXS1 (PTN004476729).
- SF24, Setaria italica — K4AFM5 (PTN008355637), K4ALM8 (PTN008355636).
- SF24, Triticum aestivum — A0A3B6NRQ8 (PTN007654356), A0A3B6PMB2 (PTN007648681), A0A3B6QF15 (PTN004485086).
- SF27, Brassica campestris — M4DTX2 (PTN004476768).
- SF27, Brassica napus — A0A078J312 (PTN007648701), A0A078JCF4 (PTN007648700).
