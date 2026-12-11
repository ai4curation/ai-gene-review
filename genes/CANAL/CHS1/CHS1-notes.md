# CHS1 Notes

## 2026-11-30

- Fetched `CANAL/CHS1`, yielding 18 GOA rows: six `chitin synthase
  activity` rows, four `chitin biosynthetic process` rows, three septal or
  plasma-membrane location rows, two generic `membrane` rows, one
  `hexosyltransferase activity` parent, one `cellular bud neck` transfer, and
  one S. cerevisiae CHS2-derived `mitotic actomyosin contractile ring
  contraction` transfer.
- Accepted the direct C. albicans chitin synthase activity and chitin
  biosynthesis rows. The two older abstract-only cloning papers establish
  UDP-GlcNAc-dependent membrane chitin synthase activity, and Munro et al.
  show that repressing CHS1 eliminates the primary septum in yeast and hyphae.
- Accepted the PTHR22914 catalytic, chitin-biosynthesis, plasma-membrane, and
  cell-septum IBAs. The local PTHR22914 review already assesses the broad
  chitin synthase node and the fungal class I/II septal location node as sound.
- Accepted Lenardon et al.'s `cell septum` row and the EnsemblFungi
  `cellular bud neck` row because functional Chs1-YFP was observed at the
  yeast septum; kept the hyphal septum inference in suggested experiments
  because Chs1-YFP was not detectable in hyphae.
- The early Au-Young/Robbins and Sudoh papers reported shorter 776-aa and
  775-aa ORFs, whereas Q5A594 is 1026 aa and Lenardon et al. detected
  Chs1-YFP at the predicted 116 kDa size for the current model. The older
  papers still support the CHS1 locus and enzyme activity, but not the modern
  entry's full sequence boundary.
- Marked both `membrane` rows as too general now that the review keeps plasma
  membrane and cell septum, modified the InterPro2GO `hexosyltransferase
  activity` row to `chitin synthase activity`, and marked the EnsemblFungi
  actomyosin-ring contraction transfer as over-annotated for Candida because
  the C. albicans evidence stops at septal chitin synthesis.
- Proposed `GO:0031671 primary cell septum biogenesis` to capture the structure
  CHS1 builds, complementary to `GO:0006031` chitin biosynthetic process, which
  captures the polymer it makes.
