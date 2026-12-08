# PGA13 curation notes

## Literature and annotation search

- `just fetch-gene CANAL PGA13` on 2026-12-07 returned seven GOA rows: one
  CGD `GO_REF:0000015` MF ND row, a UniProtKB-SubCell generic membrane IEA row,
  and five CGD rows from Gelis et al. 2012 for fungal cell-wall localization,
  filamentous growth, population filamentous growth, fungal-type cell-wall
  organization and negative regulation of flocculation.
- The Q5A343 UniProtKB record is reviewed and has no PANTHER family, but it
  does place Pga13 in the PGA family through InterPro `IPR063437` and Pfam
  `PF29361`. Its features predict an N-terminal secretion signal and a
  C-terminal GPI anchor; its curated comments summarize the Gelis et al.
  wall-localization and mutant phenotypes and describe fungal GPI-CWP transfer
  from the membrane precursor to a beta-1,6-glucan wall linkage.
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

The abstract supports the existing fungal-type cell-wall and cell-wall
organization rows. The filamentation and negative regulation of flocculation
phenotypes are real but are likely downstream of the wall-architecture defect.
The increased flocculation and adherence phenotypes may be mediated by the
abstract's reported ALS up-regulation rather than by a direct anti-flocculation
activity of mature Pga13. The abstract does not say whether Gelis et al. used a
URA3-marked disruption or a complemented/reintegrant strain, so this review
keeps the deletion phenotypes but treats flocculation and filamentation as
non-core.

## Structural constituent comparator

GO:0005199 is not restricted to hydrophobin rodlet proteins. A 2026-12-08
QuickGO comparator check for `GO:0005199` returned S. cerevisiae CWP1, CWP2 and
TIP1 and returned C. albicans PIR/CIS/CSP proteins, while a local corpus search
found hydrophobin positives in EMENI rodA/dewA.
