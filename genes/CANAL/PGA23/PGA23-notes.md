# PGA23 manual curation notes

- Target: C. albicans SC5314 UniProt Q59V01; gene `PGA23`; synonyms
  `PGR23` and `SLP99`; locus `CAALFM_CR02280WA`; assembly-19 ORFs
  `CaO19.11225` and `CaO19.3740`; CGD `CAL0000196898`.
- `just fetch-gene CANAL PGA23` on 2026-12-06 seeded three current GOA
  rows: CGD molecular-function `ND`, UniProt-SubCell plasma membrane, and
  CGD `GO:0071466` from the 2007 CaFT screen.
- UniProt has no `DR   PANTHER` line for Q59V01, so PGA23 has no PAINT
  IBA rows.
- A PubMed title/abstract search on 2026-12-06 for `(Candida albicans)
  AND (PGA23 OR PGR23 OR SLP99 OR "CaO19.11225" OR "CaO19.3740" OR
  CR_02280W_A OR Q59V01)` found transcriptional, GPI-prediction,
  chemical-genetic and insertion-mutant papers, but no paper identifying
  a direct ligand, substrate or catalytic activity for Pga23.
- The UniProt RN FUNCTION and INDUCTION references were also checked. The
  fetched Sohn et al. 2006 cache supports adhesion-dependent PGA23
  transcription, and UniProt records additional induction evidence from
  Rim101-, CYR1-, SSN6- and milbemycin-response studies, but these entries do
  not identify a direct Pga23 activity.
- Sohn et al. 2006 found adhesion-dependent transcription of the predicted
  GPI-protein genes `PGA23` and `PGA7` alongside `PRA1` and `HWP1`;
  the cached PMID:17042758 abstract supports the PGA23 induction claim
  but reports expression rather than a PGA23 mutant phenotype.
- Xu et al. 2007 used barcoded C. albicans heterozygous deletion strains
  in chemical-genetic fitness tests and put the per-gene z-scores in
  Table S1. The full-text cache for PMID:17604452 does not include Table
  S1 and the article body does not mention PGA23, so CGD's
  xenobiotic-response row remains unverified here.
- Park et al. 2009 constructed a `pga23/PGA23` insertion mutant after
  finding increased PGA23 transcript after epithelial and endothelial-cell
  contact. The cached PMID:19700637 abstract names only YCK2, VPS51 and UEC1 as
  genes required for host-cell damage or antimicrobial-peptide phenotypes, and
  it does not expose a PGA23-specific result.
- Degani et al. 2016 found that PGA23 was induced in the cell-wall class
  of the hyphal wall stress response in phr1Delta cells, but they used
  PGA23 as a wall-stress marker rather than testing Pga23 protein
  localization or function.
