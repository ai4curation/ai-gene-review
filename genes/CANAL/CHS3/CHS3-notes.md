# CHS3 Notes

## 2026-11-30

- Fetched `CANAL/CHS3`, yielding six GOA rows: two `chitin synthase activity`
  rows, two `plasma membrane` rows, one `chitin biosynthetic process` row, and
  one `hexosyltransferase activity` InterPro2GO parent.
- Tried `just deep-research CANAL CHS3 --provider perplexity`; the first run
  showed that `templates/` was missing from the sparse checkout and the second
  reached `deep-research-client`, which reported that `perplexity` was not an
  available provider in this environment. Added a manual deep-research file
  with the C. albicans CHS3 primary evidence instead.
- Reused the local PTHR22914 PAINT cache and review for the broad
  chitin-synthase activity and chitin-biosynthesis node `PTN001115588` and the
  class IV plasma-membrane node `PTN001115657`.
- Fetched the missing Bulawa et al. and Mio et al. PMIDs without `--force`.
  NCBI exposed PMCID values for both, but the PMC HTML fallback returned 403
  and the local cache therefore contains abstract-only records.
- Accepted the chitin synthase activity and chitin biosynthetic process rows.
  The two early chs3 disruption papers establish major CHS3-dependent wall
  chitin, and Lenardon et al. show by shadow-cast TEM that chs3 cells lack the
  short chitin rodlets found through most of the wild-type cell wall.
- Accepted the plasma-membrane IBA and IEA as synthesis rows. The direct
  C. albicans Chs3-YFP data localize the enzyme to the mother-bud neck,
  growing bud tip and wall, hyphal tip, and hyphal septum rather than
  resolving plasma membrane by themselves, but PAINT's class IV node and Chs3
  topology support the membrane assignment.
- Added new IDA cellular-component rows for the cellular bud neck, cellular bud
  tip, hyphal tip, and cell septum because Lenardon et al. directly observed
  endogenously expressed Chs3-YFP at those sites in yeast or hyphal cells.
- Kept CHS3 chitin synthase activity on genetic and phylogenetic evidence. The
  local C. albicans evidence shows CHS3-dependent short rodlets and wall
  chitin, but Chs2p dominates measurable mixed-membrane activity and the local
  cache does not contain a purified or immunoenriched Chs3p activity assay.
- Modified the `hexosyltransferase activity` parent to exact `chitin synthase
  activity`, matching the CANAL/CHS1 decision for the same InterPro:IPR004835
  evidence source.
