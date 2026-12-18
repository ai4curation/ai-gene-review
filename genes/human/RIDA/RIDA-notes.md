# Human RIDA evidence notes

## Enzyme and RNA activities

Lambrecht et al., Figure 8, compare human UK114 with other homologs in the threonine-derived imine assay. Human UK114 accelerates formation of 2-ketobutyrate. Figure 7 uses bacterial YjgF in the serine-derived imine assay. It does not report a human pyruvate trace. The two human EXP annotations therefore differ in their experimental provenance. Goat UK114 independently favors 2-iminopropionate. Degani et al. reference 3 is PMID:23386433. Figure 1B tests human UK114 with serine and IlvA in the IlvE protection assay. It measures residual IlvE activity downstream of the reactive intermediate. This supports a human experimental assignment, with a different primary reference from the GOA row. [Lambrecht, Schmitz and Downs, Fig. 1B](https://pmc.ncbi.nlm.nih.gov/articles/PMC3565831/) The publication cache for Lambrecht et al. contains the abstract. Figures 7 and 8 were read in the published article. [Lambrecht et al., Figures 7–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3270999/) · [Degani et al.](https://pubmed.ncbi.nlm.nih.gov/29565811/)

Human p14.5 suppresses protein synthesis in reticulocyte lysate. The rat ortholog cleaves RNA in vitro, producing 3′ monophosphates. In human cells HRSP12 binds target RNAs and bridges YTHDF2 to the endoribonuclease RNase P/MRP. Glucocorticoid receptor-mediated decay also depends on HRSP12. Its trimerization mutants affect complex assembly. Neither human decay experiment establishes the end chemistry of an intrinsic human nuclease. [Human lysate study](https://pubmed.ncbi.nlm.nih.gov/8973653/) · [Rat product analysis](https://pubmed.ncbi.nlm.nih.gov/10400702/) · [Human adaptor study](https://pubmed.ncbi.nlm.nih.gov/30930054/) · [Glucocorticoid receptor-mediated decay](https://pubmed.ncbi.nlm.nih.gov/27798850/)

## Compartment evidence

The human Reactome catalyst for R-HSA-9014641 is R-HSA-9014634, displayed as `HRSP12 [cytosol]`. The reference entity is P52758. [Reactome physical entity](https://reactome.org/content/detail/R-HSA-9014634)

Human MitoCarta3.0 lists RIDA (P52758) in the mitochondrial matrix. Its evidence field includes `APEX_matrix`, which identifies matrix-directed labeling in human HEK293 cells. Rat liver fractionation independently resolves the mitochondrial matrix. Separately, fractionation and immunogold microscopy place UK114 in rat liver peroxisomes. The two human GOA peroxisome ISS rows have the same rat donor and different assignment dates, 20170419 and 20240916. [Human MitoCarta3.0, RIDA row](https://sites.broadinstitute.org/mitocarta/human-mitocarta30) · [Evidence code definitions](https://www.broadinstitute.org/mitocarta30-documentation) · [Rat mitochondria](https://pubmed.ncbi.nlm.nih.gov/11003673/) · [Rat peroxisomes](https://pubmed.ncbi.nlm.nih.gov/17416349/)

The authors’ Urinary Exosome Protein Database lists heat-responsive protein 12, HRSP12, accession NP_005827. The HRSP12 row lists studies 1 and 2, including Gonzales et al. This identifies RIDA as urinary extracellular exosome cargo. The separate B-cell study reports the total exosome proteome. Its abstract does not identify an interaction between RIDA and MHC II. [Urinary exosome protein table](https://esbl.nhlbi.nih.gov/UrinaryExosomes/) · [Urinary study](https://pubmed.ncbi.nlm.nih.gov/19056867/) · [B-cell study](https://pubmed.ncbi.nlm.nih.gov/20458337/)

The Perplexity provider was unavailable. These notes document the manual literature and database review.

## Active-site and trafficking evidence

Human P52758 has Tyr21, Ser34, Asn93, Arg107 and Glu122 at the same numbered positions as goat UK114, and Ala109 at the position compared with E. coli TdcF Cys107. Degani et al. aligned the goat residues to the bacterial deaminase site and reported 85% goat–human sequence identity. The comparison supports imine catalysis. No RNA cleavage site is identified by this alignment. [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5979572/)

MitoCoP Table S1B contains the following human inventory row. “blank” denotes an empty workbook cell. [Original Table S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC8664129.1/mmc2.xlsx)

| Sheet B row | Group | Accession | Gene | MitoCoP | MitoCoP identified | MitoCoP validated |
| --- | --- | --- | --- | --- | --- | --- |
| 892 | 5024 | P52758 | RIDA | 1 | blank | blank |

MitoCarta matrix APEX and rat fractionation support a mitochondrial pool. Human p14.5 also reaches yeast mitochondria, whereas yeast Hmf1p requires a leader fusion in the same study. In discussing earlier mammalian studies Degani et al. reported no evidence for mitochondrial import. The human mature chain begins with acetylated Ser2. Together these observations support localization while leaving the route into human mitochondria open. Cytosol is the only assigned site of the core deaminase reaction because Reactome places the threonine catabolic catalyst there. Matrix labeling gives a location without measuring substrate turnover. [Yeast and rat study](https://pubmed.ncbi.nlm.nih.gov/11003673/) · [Mammalian comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC5979572/)
