# Human AGMAT (GDAH)

The release 19 family inventory contains one reviewed human protein, Q9BSE5, in PTHR11358:SF26. The 38 human GOA records include three IBAs on PTN004253691 and 21 distinct IntAct partners. Each source row has its own review entry.

## Which substrates distinguish this enzyme?

Sinn et al. tested two human variants against agmatine and a panel of guanidino acids. Both hydrolyzed guanidinobutyrate and taurocyamine. Both variants hydrolyzed guanidinopropionate. R105 turned it over more slowly than the two preferred substrates. G105 turnover was detectable only at concentrations well above the reported human range. G105 also had residual activity against arginine. A negative head group opposite the guanidino group favors turnover. The agmatine assay was negative for both variants. This result directly tests the proposed human activity behind Reactome R-HSA-350604. Repoint the mitochondrial AGMAT entity to RHEA:19501 and RHEA:75931 and record RHEA:16029 as a concentration-dependent secondary reaction of both variants. The release of urea from a guanidino group is insufficient evidence for participation in the urea cycle. [Sinn et al., substrate panels and discussion](https://doi.org/10.1038/s41598-022-26655-4)

On the same family node, bacterial GbuA participates in arginine catabolism by processing a downstream intermediate. That experiment does not establish the source of the intermediate in human mitochondria. The human substrate preference has physiological support from metabolite associations discussed by Sinn et al., but those associations do not measure flux through the bacterial pathway. [GbuA biochemical and pathway experiments](https://pubmed.ncbi.nlm.nih.gov/12029055/)

## Location and interactions

Morgenstern et al. include Q9BSE5 in supplement S1B of their human mitochondrial proteome study. Row 55 identifies AGMAT and puts it in MitoCoP. Sub-compartment and reaction flux cannot be assigned from this row. MitoCarta3.0 specifically assigns Q9BSE5 to the matrix. MitoCarta integrates multiple evidence types, including TargetP for Q9BSE5. Its matrix assignment and the predicted presequence can share evidence. The retained extracts identify the MitoCoP cells and the MitoCarta fields. [MitoCoP study](https://pubmed.ncbi.nlm.nih.gov/34800366/)

The quantitative PDZ study measured domains against peptide motifs. It supports fragment binding for the scored pairs. Whether the mature mitochondrial enzyme uses these interactions in vivo remains open. The DCX interaction comes from an independent affinity-purification screen. [PDZ study](https://pubmed.ncbi.nlm.nih.gov/36115835/) and [BioPlex study](https://pubmed.ncbi.nlm.nih.gov/33961781/)

## Process modeling and literature search

Purified GATM makes substrates that purified AGMAT can hydrolyze. The authors also discuss alternative endogenous sources. The two activities establish compatible reactions in vitro, while a coupled pathway in human tissue remains a hypothesis. The production GO-CAM gene-product index had no Q9BSE5 entry. Neither the arginase pathway module nor the polyamine module models the demonstrated human reaction.

Manual review used the substrate study in full, MitoCoP supplement S1, the interaction studies, the GbuA substrate paper, PAINT release 19 and the Reactome catalyst entity. The Perplexity provider was unavailable for this checkout.

A QuickGO search for “taurocyamine” on 2026-12-18 returned only GO:0050324 (kinase), and “guanidinoethanesulfonate” returned no hits. OLS returned no GO term for RHEA:75931. GO:0047972 defines beta-alanine release from guanidinopropionate and cross-references RHEA:16029. UniProt lists both reactions under EC 3.5.3.17.
