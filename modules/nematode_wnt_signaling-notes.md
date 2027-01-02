# Nematode Wnt signaling module notes

Concrete C. elegans Wnt module built 2026-12-31 with downstream/receptor reviews
(mig-1, lin-17, mom-5, cfz-2, cam-1, lin-18, bar-1, pop-1, apr-1, axl-1, kin-19,
pry-1, lit-1, mom-1, mig-14, mig-5). Ligand annotons cite PR #11270 (egl-20) and
PR #11454 (mom-2, lin-44, cwn-1, cwn-2) without assuming merge; quoted
publication files are duplicated into this PR. Boundary annotons without gene
reviews: dsh-1, dsh-2, sys-1, wrm-1, sfrp-1. Excluded: hmp-2 (junctional),
cul-1 execution step (named), mom-3/4/6, vertebrate DKK/WIF/RSPO systems.
Canonical vs Wnt-asymmetry routes share POP-1 with opposite level logic.
Frizzled direct Wnt binding is weak/unclaimed in Green et al. Table S3 and is
not claimed; CAM-1/ROR binding was shown in vitro.
Revised after claude-review: annoton quotes re-selected to bear on each claim; Wnt-asymmetry route modelled under GO:0016055 (WRM-1/POP-1), not GO:0035567; AXL-1 labelled Axin-like adaptor without asserting destruction-complex membership.
