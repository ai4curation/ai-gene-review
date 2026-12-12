# ITGB5 notes

Manual review from cached UniProt, GOA, Reactome, PANTHER and primary-publication caches. OpenAI deep research was unavailable in this checkout, so no provider-authored deep-research file was generated.

## Summary

ITGB5 is the beta5 subunit of alphaV beta5, an RGD-binding vitronectin receptor. The core review keeps alphaV beta5 complex formation, plasma-membrane receptor activity, cell-matrix adhesion and integrin-mediated signaling. The beta5-specific TGF-beta/ventral stress-fiber branch is retained as a supported specialized output of the beta5 cytoplasmic tail.

## Annotation decisions

- Bare `GO:0005515` rows were removed under the protein-binding policy; the alphaV beta5 heterodimer is represented by the cellular-component complex row rather than by recasting an ITGAV protein-binding row as a molecular function.
- PMID:24036928 supports beta5-dependent TGF-beta-induced ventral stress-fiber assembly, not direct epithelial cell-cell adhesion.
- PMID:23154389 shows ITGB5 upregulation during definitive-endoderm differentiation but functionally knocks down ITGA5 and ITGAV, not ITGB5, so the endoderm BP row is over-extended.
- The HDA focal-adhesion row was kept as non-core, while the exosome row was left `UNDECIDED` because that cached proteomics paper does not give row-specific ITGB5 text.
- PAINT `GO:0033627` is obsolete and duplicates the active `GO:0007160` root node, so the IBA row is marked over-annotated with a family-level `TERM_SUPERSEDED` PAINT assessment.
