# CSA6 notes

## Literature search

CSA6 is a recently named *Candida albicans* gene. A PubMed title/abstract search for
`("CSA6" OR "Csa6" OR "ORF19.1447" OR "orf19.9022" OR "CAALFM_C201420CA" OR "C2_01420C_A" OR "CAL0000194943" OR "A0A1D8PGB8") AND Candida`
on 2026-12-05 returned only PMID:35869076.

PMID:35869076 is the primary characterization paper. Jaitly et al. identified
CSA6 in an overexpression screen for genes whose overexpression increased
chromosomal instability in a *C. albicans* reporter, found that Csa6 is
restricted to a subset of the CUG-Ser clade, colocalized Csa6 with the
spindle-pole-body markers Tub4, Spc110 and Cmd1, and used MET3-promoter
shutdown to show that Csa6 depletion arrests cells in late anaphase/telophase
with an aberrantly hyper-elongated mitotic spindle
[source: PMID:35869076 "These results showed that Csa6 constitutively localizes to the SPBs, close to the KTs, in cycling yeast cells of C. albicans (Fig. 2c, d)."].

The same study supports a positive role in mitotic exit rather than only a
generic cell-cycle-arrest phenotype: Csa6 depletion left most anaphase cells
with the MEN GTPase Tem1 on only one of the two spindle pole bodies, SOL1
overexpression let Csa6-depleted cells exit mitosis but not cytokinesis, and
deleting BUB2 partially suppressed the Csa6-depletion growth defect
[source: PMID:35869076 "These results suggest that Csa6 functions at the proximal end of the MEN signaling pathway. Altogether, our results demonstrate that Csa6 is required for mitotic exit and thus essential for viability in C. albicans."].

## Curation notes

- CSA6 has no UniProt/PANTHER family cross-reference and no PAINT IBA rows in
  the current GOA seed, so this review rests on the *C. albicans* Jaitly et al.
  experiments, UniProt's curation of that paper, and the local PubMed synonym
  search above.
- The Jaitly et al. paper establishes spindle pole body localization and a role
  in mitotic spindle-pole-body organization and mitotic exit, but it does not
  identify a molecular activity such as a catalytic, DNA-binding, RNA-binding or
  protein-binding activity for Csa6. The CGD molecular-function ND row is
  therefore still a true MF knowledge gap.
- The CGD cellular-component and biological-process ND rows are stale: both
  are dated 2026-01-28 and postdate the 2022 Jaitly et al. paper and the
  2023-12-13 UniProt experimental GO rows seeded from that paper.
- UniProt's CSA6 subcellular-location note says Csa6 also localizes to the bud
  neck and buds, but the bud-neck/cable statements in Jaitly et al. describe
  Cmd1-GFP in the dual-label Fig. 2e panel, not Csa6-mCherry
  [source: PMID:35869076 "Note that Cmd1 is also localized at the bud neck and as cables inside the cell in e."].
- CSA6 is not annotated to a kinetochore or chromosome-segregation term here.
  Csa6 overexpression was identified in a chromosome-instability screen, Csa6
  depletion increased the Cse4 level, and spindle pole bodies are near
  kinetochores, but those are phenotypic or proximity readouts rather than direct
  evidence that Csa6 acts at the kinetochore or in a chromosome-segregation
  mechanism separate from spindle-pole-body organization and mitotic exit.
- The review also does not propose mitotic spindle elongation or a Tem1 protein
  localization term. The hyper-elongated anaphase spindle is likely downstream
  of the MEN block, and the single asymmetric Tem1 localization assay is evidence
  for the proposed mitotic-exit row rather than direct evidence that Csa6
  regulates Tem1 localization.
