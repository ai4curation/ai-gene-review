# C. glabrata MSS11 notes

## 2026-12-11 review

- Scope: CANGA MSS11 is CAGL0F07667g / Q6FTZ3, a reviewed C. glabrata
  Swiss-Prot protein with a LisH domain. The fetched record has no PANTHER
  family, and CANGA has no organism-wide PAINT IBA rows, so this review rests
  on exact-species CGD experimental evidence and by-similarity UniProt
  locations.
- Deep research: `just deep-research CANGA MSS11 --provider perplexity` did
  not create a provider file because that provider was unavailable in this
  runtime; this file records manual notes from the fetched GOA, UniProt record
  and exact-species Wang et al. full text instead.
- Direct experimental evidence: all CGD experimental rows in the fetched GOA
  use Wang et al. 2023, PMID:38239503. The PMC full text is cached and was
  checked. Wang et al. made an ATCC 2001 mss11 null mutant, a complemented
  strain and an overexpressed Mss11-3xFLAG strain; ChIP-seq recovered
  promoter-region Mss11 occupancy, including upstream of EPA1 and EPA6 and at
  SIR4, RIF1 and RAP1 promoters; RT-qPCR found EPA1/EPA6 expression decreases
  and SIR4/RIF1/RAP1 expression increases in the null mutant.
- Phenotypes: Wang et al. complemented the null mutant and showed MSS11 is
  required for normal epithelial adhesion to 293T and Caco-2 cells, biofilm
  biomass by crystal violet staining, biofilm metabolic activity by XTT, normal
  mature-biofilm structure by scanning electron microscopy, and virulence in
  Galleria mellonella.
- Cellular component: No exact-species fluorescence, fractionation or
  endogenous-localization assay was found; Wang et al. mapped DNA occupancy
  with an ectopic PDC1-driven Mss11-3xFLAG strain but did not localize native
  Mss11. UniProt's cytoplasm and nucleus rows are retained as plausible
  non-core by-similarity projections.
