# Nf-YB notes

- GOA rows are on UniProt Q8ST61 (TrEMBL, FBgn0032816, CG10447); module expected Q7KT34, a newer TrEMBL entry (June 2026) with the same 156-aa sequence and no GOA rows. Review kept on Q8ST61.
- Histone-fold subunit; NF-Y [source: PMID:23470843 "It consists of three different subunits, NF-YA, NF-YB and NF-YC, all of which are required for formation of the NF-Y complex and DNA-binding"].
- Eye disc: apoptosis and R7 differentiation [source: PMID:23470843 "knockdown specifically inhibited R7 photoreceptor cell differentiation, independent of the apoptotic function"]; debcl ChIP [source: PMID:23470843 "In chromatin immunoprecipitation assays with anti-dNF-YB antibody and S2 cells, the debcl gene promoter region containing the NF-Y consensus was effectively amplified in immunoprecipitates"].
- Deep research (falcon) available: Nf-YB-deep-research-falcon.md.

## Follow-up on description sources (2026-11-01)

- MAPK: the Alliance automated text includes "positive regulation of MAPK cascade", from a FlyBase GO row not in our GOA snapshot. The evidence is indirect: NF-Y supports *sev* transcription upstream of the MAPK cascade [source: PMID:23470843 "Expression of the sev gene, or the D-raf gene, a downstream component of the MAPK cascade, could rescue the rough eye phenotype and the loss of R7 signals in dNF-YB knockdown flies"]. Added to the description as biology; no new annotation (NF-YB regulates transcription of a pathway component, not the cascade itself).
- Thorax: FlyBase says Nf-YB "is involved in eye and thorax development". The thorax study knocked down NF-YA, not NF-YB [source: PMID:18233955 "Knockdown of Drosophila NF-YA (dNF-YA) in the notum compartment of wing discs by a pannir-GAL4 and UAS-dNF-YAIR mainly resulted in a thorax disclosed phenotype"]. The paper is abstract-only here, so an NF-YB-specific thorax phenotype could not be verified. No change to annotations.
