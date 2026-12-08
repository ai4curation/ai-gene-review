# RHD3 curation notes

## Literature and annotation search

- `just fetch-gene CANAL RHD3` on 2026-12-07 returned 15 GOA rows:
  one CGD `GO_REF:0000015` MF ND row, a UniProtKB-SubCell generic
  membrane IEA row, two extracellular-region rows, a plasma-membrane row,
  three fungal-type cell-wall rows, one cell-surface row, four yeast-form
  cell-wall rows, one hyphal cell-wall row and one fungal-type cell-wall
  organization row.
- The Q5A5U4 UniProtKB record is reviewed and has no PANTHER family. It
  records an N-terminal signal peptide, a C-terminal GPI-anchor signal, the
  `SIMILARITY: Belongs to the SRP1/TIP1 family` line, direct support from the
  RHD3/PGA29 paper for wall localization and mutant phenotypes, and induction
  evidence from wall-proteomics experiments.
- A PubMed title/abstract search on 2026-12-07 for `(Candida albicans)
  AND (RHD3 OR Pga29 OR PGA29 OR Q5A5U4 OR LDG7 OR CaO19.12765 OR
  CaO19.5305)` returned five RHD3/Pga29 hits: PMID:20533408, the de Boer Pga29
  deletion paper; PMID:18227255 and PMID:21602216, the Sosinska and Heilmann
  wall-proteomics papers; PMID:21097664, the Schild Sap9/Sap10 cleavage paper;
  and PMID:24090751, the Vavala/Angiolella micafungin-overexpression paper.
  These papers localize or perturb Rhd3/Pga29 but do not identify a catalytic
  reaction, host or fungal ligand, or direct binding partner for the mature
  wall protein.

## Interpretation

Rhd3/Pga29 should be reviewed primarily as a yeast-enriched GPI cell-wall
protein. de Boer et al. showed that Pga29 is covalently linked to the
beta-1,3-glucan wall framework through beta-1,6-glucan, is O-glycosylated,
and is most abundant in the yeast wall. Deleting PGA29 significantly reduces
cell-wall mannan and virulence but does not strongly impair wall integrity,
adhesion or hypha formation.

Secretome and plasma-membrane proteomics rows are plausible but not core.
The extracellular rows likely capture low-level release of a wall protein or
hyphal secretome carry-over, and the plasma-membrane row probably captures the
GPI-anchored precursor before phospholipid removal and transfer to wall
beta-glucan.
