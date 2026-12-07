# RBT1 notes

## 2026-12-06 review

- `RBT1_CANAL` has no `DR   PANTHER` line in the fetched Swiss-Prot record, so
  the current review has no PAINT/IBA rows to adjudicate.
- NCBI PubMed search `((Candida albicans[Title/Abstract]) AND
  (RBT1[Title/Abstract] OR RBT99[Title/Abstract] OR
  CaO19.1327[Title/Abstract] OR CaO19.8907[Title/Abstract] OR
  CAALFM_C403520CA[Title/Abstract] OR
  CAL0000185934[Title/Abstract]))` on 2026-12-06 returned 19 records.
- The RBT1 PubMed query returned 19 records; together with the GOA-cited
  wall-proteome papers, those papers support Rbt1 wall localization,
  cell-wall-integrity, mating, biofilm, surface-adhesion and intestinal
  epithelial entry phenotypes. Monniot et al. 2013 make the molecular-function
  ND stale by showing that Rbt1 confers S. cerevisiae surface adhesion to
  polystyrene and is required for native C. albicans hyphal aggregation, but
  they do not identify the direct fungal or abiotic surface bound by Rbt1.
- Castillo et al. 2008, Maddi et al. 2009, Sorgo et al. 2010 and Heilmann et
  al. 2011 are abstract-only in the local publication cache. The abstracts
  establish their wall-proteome or secretome assay designs but not the
  individual Rbt1 peptides curated by CGD.
- Plaine et al. 2008 found a calcofluor-white phenotype, but not an SDS or
  hyphal-growth phenotype, in a supplied rbt1 deletion strain in their GPI-wall
  protein mutant screen. That supports a secondary wall-organization row rather
  than a direct wall-biosynthetic activity.
- Bègue et al. 2025 showed that rbt1/rbt1 cells have reduced Caco-2 invasion
  despite normal adhesion, that rbt1/rbt1 supernatants fail to weaken epithelial
  barrier integrity, and that an rbt1 allele lacking Kex2 sites flanking the
  61-72 peptide region also loses secretome activity. Figure S12 reports no
  adhesion defect for the rbt1/rbt1 mutant, so the CGD invasion annotation
  reflects tight-junction weakening and internalization rather than initial
  host-cell adhesion.
- RBT1 differs from HWP2 at the MF boundary. HWP2 has a direct
  flo11-complementation paper in which heterologous HWP2 expression gave an
  S. cerevisiae flo11 null adhesive properties similar to a pathogen, while
  Monniot et al. did not test RBT1 in flo11 and found that RBT1 overexpression
  did not increase C. albicans adhesion to HeLa or Caco-2 host cells. The
  surface-display and rbt1/rbt1 aggregation results still justify broad
  `GO:0098631 cell adhesion mediator activity`, but not a host-cell-specific
  adhesion MF.
