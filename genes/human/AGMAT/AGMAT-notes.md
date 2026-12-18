# Human AGMAT (GDAH)

The release 19 family inventory contains one reviewed human protein, Q9BSE5, in PTHR11358:SF26. The 38 human GOA records include three IBAs on PTN004253691 and 21 distinct IntAct partners. Each source row has its own review entry.

## Which substrates distinguish this enzyme?

Sinn et al. tested two human variants against agmatine and a panel of guanidino acids. Both hydrolyzed guanidinobutyrate and taurocyamine. R105 also hydrolyzed guanidinopropionate, whereas G105 had residual activity against arginine. A negative head group opposite the guanidino group favors turnover. The agmatine assay was negative for both variants. This result directly tests the proposed human activity behind Reactome R-HSA-350604. Retain that record's mitochondrial catalyst location and request correction of its reaction assignment. The release of urea from a guanidino group is insufficient evidence for participation in the urea cycle. [Sinn et al., substrate panels and discussion](https://doi.org/10.1038/s41598-022-26655-4)

On the same family node, bacterial GbuA participates in arginine catabolism by processing a downstream intermediate. That experiment does not establish the source of the intermediate in human mitochondria. The human substrate preference has physiological support from metabolite associations discussed by Sinn et al., but those associations do not measure flux through the bacterial pathway. [GbuA biochemical and pathway experiments](https://pubmed.ncbi.nlm.nih.gov/12029055/)

## Location and interactions

Morgenstern et al. include Q9BSE5 in supplement S1B of their human mitochondrial proteome study. Row 55 identifies AGMAT and puts it in MitoCoP. Sub-compartment and reaction flux cannot be assigned from this row. The retained source extract gives the workbook and cells. [MitoCoP study](https://pubmed.ncbi.nlm.nih.gov/34800366/)

The quantitative PDZ study measured domains against peptide motifs. It supports fragment binding for the scored pairs. Whether the mature mitochondrial enzyme uses these interactions in vivo remains open. The DCX interaction comes from an independent affinity-purification screen. [PDZ study](https://pubmed.ncbi.nlm.nih.gov/36115835/) and [BioPlex study](https://pubmed.ncbi.nlm.nih.gov/33961781/)

## Process modeling and literature search

Purified GATM makes substrates that purified AGMAT can hydrolyze. The authors also discuss alternative endogenous sources. The two activities establish compatible reactions in vitro, while a coupled pathway in human tissue remains a hypothesis. The production GO-CAM gene-product index had no Q9BSE5 entry. Neither the arginase pathway module nor the polyamine module models the demonstrated human reaction.

Manual review used the substrate study in full, MitoCoP supplement S1, the interaction studies, the GbuA substrate paper, PAINT release 19 and the Reactome catalyst entity. The Perplexity provider was unavailable for this checkout.
