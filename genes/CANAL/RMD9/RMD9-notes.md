# RMD9 curation notes

## Literature and annotation search

- `just fetch-gene CANAL RMD9` on 2026-12-07 returned seven GOA rows: two
  CGD `GO_REF:0000015` ND rows, two homology-derived mitochondrial inner
  membrane rows from UniProt, and three CGD IMP biological-process rows from
  Bonhomme et al. 2011.
- The reviewed Q5A2V2 UniProt record has no PANTHER family for
  *C. albicans* RMD9. It predicts an N-terminal mitochondrial transit peptide
  and transfers the *S. cerevisiae* RMD9 mitochondrial inner-membrane,
  matrix-side RNA-binding-protein description by similarity.
- A PubMed title/abstract search for `(RMD9[Title/Abstract] OR
  orf19.7459[Title/Abstract] OR CAALFM_C306700CA[Title/Abstract] OR
  Q5A2V2[Title/Abstract]) AND Candida` on 2026-12-07 found only PMID:31209012,
  a *S. cerevisiae* high-copy antifungal-resistance screen whose abstract
  mentions *Candida albicans* homologs of genes other than RMD9. No direct
  *C. albicans* Rmd9 molecular-function or localization assay was found.

## Bonhomme et al. 2011

The local PMID:21414038 cache is abstract-only. The Wiley full text shows that
Bonhomme et al. constructed a homozygous `orf19.7459` deletion strain, CEC298,
in the SC5314-derived BWP17 auxotrophic background with URA3 restored. The
paper identifies `orf19.7459` as the *C. albicans* counterpart of
*S. cerevisiae* RMD9 and states:

> strong impact on both biofilm and planktonic growth, suggesting that the
> biofilm defect was a consequence of the overall requirement of orf19.7459 for
> growth

The Table 1 row for CEC298 reported a biofilm biomass value of 0% relative to
wild type, but it also scored defective planktonic growth kinetics and
saturation at both 30 and 37 degrees C. The RMD9-specific result therefore
supports a severe growth defect, not a direct or specific role for Rmd9 in
filamentous growth at neutral pH or biofilm formation.
