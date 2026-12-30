# IFF8 notes

## 2026-12-06 review

- `IFF8_CANAL` has no `DR   PANTHER` entry in the fetched Swiss-Prot record, so
  the review has no PAINT/IBA rows to adjudicate.
- A PubMed title/abstract search for `(Candida albicans) AND (IFF8 OR Iff8 OR
  CaO19.570 OR CaO19.8201 OR C5_00710W_A OR CAALFM_C500710WA OR CAL0000190849
  OR Q59XB0)` on 2026-12-06 returned three IFF8 hits: PMID:21841123,
  PMID:24349274 and PMID:35311622.
- Boisrame et al. directly support fungal-cell-wall localization for Iff8. The
  abstract reports that V5-tagged full-length Iff8 was covalently linked to the
  beta-1,6-glucan network, whereas the Iff7/Hyr4 sequence was tested in a
  different C-terminal-Iff5 fusion.
- Monniot et al. used V5-tagged Iff8 as a cell-wall localization control in the
  RBT1 study and found that Iff8, like Rbt1, is accessible to anti-V5
  antibodies on hyphal cells but is shielded unless yeast-form cell walls are
  zymolyase-permeabilized.
- Tao et al. are the only current process evidence for IFF8. They screened
  C. albicans cell-wall mutants and found that deletion of IFF8, SPR1 or HYR4
  allowed obvious filamentous growth in the presence of mutanocyclin, supporting
  Iff8 as a contributor to mutanocyclin-dependent repression of filamentous
  growth.
- The Tao et al. paper predates CGD's 2026 biological-process ND row, but a
  QuickGO query by reference for PMID:35311622 on 2026-12-07 returned no
  C. albicans annotations. CGD therefore appears not to have curated any of the
  HYR4, SPR1 or IFF8 cell-wall-mutant phenotypes from this paper yet.
- None of the three IFF8-specific papers, the fetched GOA seed or the UniProt
  record identified a catalytic activity, a ligand or a direct molecular partner
  for Iff8.
- UniProt accession Q59XB0 is the IFF8 entry: its GN line says `Name=IFF8`, and
  its CGD cross-reference is `CAL0000190849; IFF8`. The RecName and AltName
  nevertheless both call the protein IFF7, which is a separate HYR1/IFF-family
  member tested by Boisrame et al. as the Iff7/Hyr4 C-terminal-Iff5 fusion.
