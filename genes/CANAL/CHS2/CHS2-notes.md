# CHS2 Notes

## 2026-11-30

- Fetched `CANAL/CHS2`, yielding 13 GOA rows: five `chitin synthase
  activity` rows, two `plasma membrane` rows, three `chitin biosynthetic
  process` rows, one `hexosyltransferase activity` InterPro2GO parent, and two
  `cell septum` rows.
- Automated Perplexity deep research was not rerun because the same provider
  reported itself unavailable in the preceding CANAL/CHS3 worktree. Added
  `CHS2-deep-research-manual.md` from primary C. albicans CHS2 evidence
  instead.
- Reused the local PTHR22914 PAINT cache for the broad chitin-synthase
  activity and chitin-biosynthesis node `PTN001115588` and the fungal
  class I/II plasma-membrane and cell-septum node `PTN001115700`.
- Accepted the chitin synthase activity rows. The 1994 and 1998 CHS2 null
  papers tie CHS2 to hypha-associated and microsomal chitin synthase activity,
  while the 2003 CHS8 paper shows that CHS2 and CHS8 together account for more
  than 97% of the in vitro activity in C. albicans.
- Kept the chitin biosynthetic process rows, but worded them narrowly. CHS2 is
  the major class I in vitro activity, not the source of the bulk wall chitin
  made by CHS3 or of the long microfibrils that are CHS8-dependent in
  Lenardon et al.
- Accepted the plasma-membrane IBA and IEA as synthesis rows. No CHS2-specific
  experiment in the local cache directly resolved the plasma membrane, but the
  PAINT class I/II node, multipass Phobius topology, and wall-polymerizing
  activity are concordant.
- Accepted the `cell septum` IBA and IDA from Lenardon et al. by citing the
  yeast-form Chs2-YFP septal signal. The paper did not detect Chs2-YFP in
  hyphae, so the review does not claim direct hyphal septal localization.
- Modified the generic `hexosyltransferase activity` parent to exact
  `chitin synthase activity`, matching the CANAL/CHS1 and CANAL/CHS3 handling
  of the same InterPro:IPR004835 evidence source.
