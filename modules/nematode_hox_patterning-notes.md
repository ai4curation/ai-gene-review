# nematode_hox_patterning notes

- Added in the Hox family batch (ceh-20, lin-39, egl-5 reviews) revisiting the
  mab-5 module previously rejected pending these genes; completed 2026-12-31
  per Chris's rule that modules include all relevant genes: the full six-gene
  cluster (ceh-13, lin-39, mab-5, egl-5, php-3, nob-1) and all four TALE
  cofactors (ceh-20, ceh-40, ceh-60, unc-62) are now annotons, with new
  reviews for ceh-13, php-3, nob-1, ceh-40, ceh-60 and unc-62 in this PR.
- Sign discipline: paired activator/repressor annotons where both signs are
  evidenced (lin-39, mab-5, ceh-20, ceh-60, unc-62); php-3/nob-1/egl-5
  activator-only (egl-5 efn-4 limitation is process-level GO:0000122 only;
  the GO:0001227 repressor annoton was withdrawn in review to match the
  gene review), ceh-13 unsigned (no direct target/sign known), ceh-40
  activator context redundant with ceh-20. No sign transferred across family.
  Keystone: egl-1 activated by MAB-5/CEH-20 in P11 [PMID:16421192] and
  repressed by LIN-39/CEH-20 in VC neurons [PMID:19254707].
- Boundary: pal-1 (caudal, non-cluster) and psa-3 (Meis-related NOB-1/CEH-20
  target) are context pending reviews; ceh-60 included as third Pbx paralog
  with no embryonic AP role claimed (adult intestinal heterodimer evidence);
  ceh40_cofactor deliberately has no connections (no partner-specific
  embryonic Hox edge evidenced; included as a redundant cofactor part only).
- Self-contained: quotes primary publications, not the mab-5 review (sibling
  PR #11269, not on main).
