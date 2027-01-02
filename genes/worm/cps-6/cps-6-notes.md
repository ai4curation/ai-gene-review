# cps-6 notes

Curated as part of the apoptosis module-completeness audit: cps-6 was the
central unreviewed execution gene in c_elegans_core_apoptosis (ced-8/ced-10
in PR #11456; ced-1/2/5/6/7/12 and nuc-1 already reviewed on main).

- Fetch: 29 GOA annotations seeded; PANTHER family PTHR13966 metadata fetch
  404'd from InterPro, so no phylo file; no IBA row is removed/downgraded
  (IBA rows agree with direct worm rows).
- Core: DNA endonuclease activity (GO:0004520) in apoptotic DNA
  fragmentation, mitochondrion. Nucleus (IBA) is KEEP_AS_NON_CORE, not
  core: nuclear access is implied by chromosomal DNA fragmentation and
  WAH-1 cooperation, but no cached worm study directly shows a nuclear
  CPS-6 pool. Intermembrane space row quotes PMID:27338704 directly.
- RNA endonuclease / RNA catabolic rows kept non-core: in vitro capability
  of a DNA/RNA non-specific endonuclease, no in vivo RNA substrate shown.
- Nucleic acid binding and hydrolase activity TOO_GENERAL.
