# RBR1 manual curation notes

- Target: *Candida albicans* SC5314 UniProt Q5A6M0; gene `RBR1`;
  synonyms `PGA20`, `CaO19.535`, `CaO19.8168`, `CAALFM_CR04440CA`.
- `just fetch-gene CANAL RBR1` on 2026-12-08 seeded five current
  GOA rows: CGD molecular-function ND, a UniProtKB-SubCell membrane
  IEA, and three CGD biological-process IMP rows from Lotz et al.
  2004.
- UniProt has no `DR   PANTHER` line for Q5A6M0, so RBR1 has no
  PAINT IBA rows.
- Literature boundary: the 2026-12-08 RBR1 check read the fetched
  Q5A6M0 UniProt and GOA records, the cached PMID:15189998 abstract,
  and the Lotz et al. accessible ASM/PMC full text; searched local
  Candida reviews and cached publications for `RBR1`, `PGA20`,
  `Q5A6M0`, `orf6.6747`, `CaO19.535`, `CaO19.8168`, and
  `CAALFM_CR04440CA`; and found pH-regulated transcription plus a
  low-pH filamentation phenotype for the deletion mutant, but no
  direct Rbr1 molecular-activity assay and no direct mature-protein
  localization or wall-extraction assay.
- Lotz et al. named RBR1 for repression by Rim101, found that RBR1 is
  expressed under acidic conditions and repressed at neutral pH, and
  found that rbr1/rbr1 cells failed to filament normally on acidic
  M-199 soft agar before a later likely starvation-associated hyphal
  outgrowth.
- UniProt lists predicted secreted cell-wall and membrane/GPI-anchor
  locations for Rbr1, but GOA currently has only the membrane
  SubCell projection and no cell wall or extracellular-region row.
- The GO:0036178 neutral-pH row has the wrong pH specificity for
  RBR1. GO has a pH-general filamentous-growth term, GO:0036177, but
  no acidic-pH sibling of GO:0036178, so the neutral-pH row can only be
  repointed to the pH-general term.
- The GO:0036244 neutral-pH row has the same polarity problem, but GO
  does have an acidic sibling for this cellular-response branch:
  GO:0071468, cellular response to acidic pH.
