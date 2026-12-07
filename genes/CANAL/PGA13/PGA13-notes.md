# PGA13 curation notes

## Literature and annotation search

- `just fetch-gene CANAL PGA13` on 2026-12-07 returned seven GOA rows: one
  CGD `GO_REF:0000015` MF ND row, a UniProtKB-SubCell generic membrane IEA row,
  and five CGD rows from Gelis et al. 2012 for fungal cell-wall localization,
  filamentous growth, population filamentous growth, fungal-type cell-wall
  organization and negative regulation of flocculation.
- The Q5A343 UniProtKB record is reviewed and has no PANTHER family. Its
  features predict an N-terminal secretion signal and a C-terminal GPI anchor;
  its curated comments summarize the Gelis et al. wall-localization and mutant
  phenotypes and describe fungal GPI-CWP transfer from the membrane precursor
  to a beta-1,6-glucan wall linkage.
- A PubMed title/abstract search on 2026-12-07 for `(Candida albicans) AND
  (PGA13 OR Pga13 OR Q5A343 OR CaO19.6420 OR CaO19.13778 OR CR_08510W_A)`
  returned four PGA13 hits: PMID:22343036, PMID:27411447, PMID:30530734 and
  PMID:36613809. Gelis et al. localized Pga13 and assayed deletion phenotypes;
  the other three papers detected PGA13 transcript changes in
  cell-wall-stress, SUMO-ligase-mutant or biofilm transcriptomes. None
  identified a ligand, substrate, binding partner or catalytic activity for
  Pga13.

## Gelis et al. 2012

The local PMID:22343036 cache is abstract-only. The abstract reports that
Pga13-V5 was localized to the cell wall after deglycosylation, that deletion of
PGA13 increased sensitivity to Congo red, Calcofluor white and zymolyase, and
that the mutant had poorer protoplast wall recovery, delayed filamentation,
higher surface hydrophobicity, increased adherence and increased flocculation.

The abstract supports the existing fungal-type cell-wall, cell-wall
organization, filamentous-growth and negative regulation of flocculation rows.
It does not identify a direct Pga13 molecular activity, and the mature protein
is best treated as a wall-linked GPI mannoprotein rather than a standing
membrane protein.
