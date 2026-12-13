# ITGB4 notes

Manual review from cached UniProt, GOA, Reactome, PANTHER and primary-publication caches. OpenAI deep research was unavailable in this checkout, so no provider-authored deep-research file was generated.

## Summary

ITGB4 is the beta4 subunit of alpha6 beta4, the laminin-binding integrin that anchors epithelial cells through hemidesmosomes. The reviewed core keeps plasma membrane, hemidesmosome, integrin complex, laminin receptor activity, cell-matrix adhesion and hemidesmosome assembly. S1PR/IGF1/NRG1 signaling and keratinocyte migration are kept as real but non-core contexts.

## Annotation decisions

- The S1PR2/S1PR3 rows from PMID:24851274 were retained or refined to `GO:0001664`; co-IP supports both receptors and PLA supports direct ITGB4-S1PR3 association after S1P or HGF.
- Bare `GO:0005515` rows were removed except where the same S1PR evidence supports the existing GPCR-binding term, the ITGA6 rows can be recast to `GO:0005178` integrin binding, plectin/BPAG1 rows can be recast to `GO:0008092` cytoskeletal protein binding, FAK can be recast to `GO:0019901` protein kinase binding, or Rac1 can be recast to `GO:0031267` small GTPase binding.
- PAINT `GO:0005925` focal adhesion is marked over-annotated because the supporting PAINT node is seeded by two invertebrate single-copy beta integrins and non-beta4 vertebrate paralogs, while no SF42 member seeds the row.
- PAINT `GO:0033627` is obsolete and duplicates the active `GO:0007160` root node, so the IBA row is marked over-annotated with a family-level `TERM_SUPERSEDED` PAINT assessment.
- The root PAINT cell-cell-adhesion row is over-propagated to ITGB4 from a seed clade outside beta4 in the PTHR10082 tree; the broad integrin-binding row is kept as non-core because alpha6 beta4 independently supports alpha-integrin binding.
- PMID:23154389 expression during stem-cell differentiation was not used as evidence for direct mesoderm participation by ITGB4.
- PMID:24007983 was treated as a contextual autophagy perturbation in vascular endothelial/HEK293 systems, not a core autophagy role.
