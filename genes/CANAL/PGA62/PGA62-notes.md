# PGA62 curation notes

## Fetch and evidence scope

- `just fetch-gene CANAL PGA62` on 2026-12-10 seeded nine GOA rows: a CGD
  `GO_REF:0000015` MF ND row, two fungal-type cell-wall rows, a
  UniProtKB-SubCell membrane IEA row, a CGD hyphal-cell-wall row, three
  fungal-type cell-wall-organization rows and one cellular-response-to-
  xenobiotic-stimulus row.
- The Q5AF41 UniProtKB record is reviewed. It records Moreno-Ruiz et al. for
  Pga62 wall localization and mutant cell-wall phenotypes, Maddi et al. for
  mass-spectrometry identification in cell-wall preparations, a predicted
  signal peptide, a predicted GPI-anchor amidation site, two Flocculin type 3
  repeats and no PANTHER family cross-reference.

## Primary papers

The local Moreno-Ruiz et al. PMID:19383685 cache is abstract-only. The abstract
states that Pga59 and Pga62 are short related GPI-anchored wall proteins, that
GFP fusion proteins showed Pga59 and Pga62 are cell-wall-located and
N-/O-glycosylated, and that pga59/pga59, pga62/pga62 and double-mutant
analysis showed minor hyphal-morphogenesis effects but clear altered
cell-wall-perturbant sensitivities, wall composition and TEM wall structure.
The abstract says the simultaneous PGA59/PGA62 inactivation caused high
sensitivity to Calcofluor white, Congo red and nikkomicin Z and resistance to
caspofungin, so single-mutant versus double-mutant details not visible in the
abstract should stay general unless corroborated by another full-text source.

Plaine et al. PMID:18765290 is full text. This 45-mutant GPI-protein screen
independently found that `pga62/pga62` cells were hypersensitive to Calcofluor
white, showed reduced caspofungin susceptibility, and had altered chitin and
glucan levels. The Discussion says Pga62 probably contributes to late cell-wall
assembly but that the screen could not define a specific biochemical function.

The committed Maddi et al. PMID:19555771 cache is abstract-only even though PMC
has full text. The Results list Pga62/Flo1 among six proteins identified in the
C. albicans hyphal cell wall but not in the yeast cell wall after purification,
TFMS release from the glucan/chitin matrix and LC-MS/MS.

## Structural constituent comparator

A 2026-12-10 QuickGO comparator check for GO:0005199 confirmed that the term is
not restricted to hydrophobins: it is used for fungal structural wall proteins
including Saccharomyces CWP1, CWP2 and TIP1 and Candida PIR/CIS/CSP proteins,
while a local corpus search found hydrophobin positives in EMENI rodA/dewA.
