# WASHC1 manual review notes

Falcon and the configured Perplexity fallback were unavailable in this sparse checkout on
2026-12-04, so this review used the cached WASH primary literature directly rather than a
provider deep-research file.

- WASHC1 is the canonical human WASH-family nucleation-promoting subunit in the pentameric
  WASH regulatory complex. UniProt summarizes the complex as WASH (WASHC1, WASH2P, or
  WASH3P), WASHC2A/C, WASHC3, WASHC4, and WASHC5, and the core papers place WASH on early
  and recycling endosomes where it recruits Arp2/3-dependent actin polymerization to drive
  tubule fission during retromer-dependent sorting and receptor recycling.
- PMID:19922874 is the key WASHC1 paper for early-endosome localization, FAM21/WASHC2C
  binding, alpha-tubulin binding, and CI-MPR retrograde traffic. Its summary reports that
  WASH associates with tubulin, localizes to early endosomal subdomains, and is needed for
  retromer-mediated retrograde CI-MPR trafficking through endosomal, Arp2/3/F-actin, and
  tubulin-dependent mechanisms.
- PMID:19922875 is abstract-only in this checkout. The abstract is still enough for the WASH
  complex and Arp2/3 nucleation rows because it says the WASH complex contains multiple
  subunits, including capping protein, and that purified WASH complex activates Arp2/3-mediated
  actin nucleation in vitro.
- PMID:22114305 is abstract-only, so it supports integrin recycling and invasive-cell-motility
  context but not the specific late-endosome location asserted in the EXP row.
- PMID:24344185 directly supports the MMP14/MT1-MMP exocytic branch: WASH and exocyst are
  found on MT1-MMP-positive late endosomes, WASH knockdown reduces MT1-MMP exocytosis, and
  reduced MT1-MMP delivery explains the matrix-remodeling and invasion phenotypes. The
  matrix-disassembly GO row is therefore an over-annotation: WASH executes endosomal
  exocytosis, not the downstream collagen cleavage.
- PMID:23452853 and PMID:23974797 describe regulatory extensions: WASH K220 ubiquitination
  by the MAGE-L2-TRIM27/Ube2O pathway activates endosomal actin nucleation for retromer
  transport, and WASH binding to BECN1 suppresses BECN1 ubiquitination and autophagy. These
  are real but secondary to the core WASH-complex endosomal sorting function.
- The 2025 HPV row in the WASHC1 UniProt record is not in GOA yet: UniProt says WASHC1 is a
  "(Microbial infection) Nucleation-promoting factor that plays a major role in human
  papillomavirus infection by facilitating branched actin-driven scission in endocytosis",
  but PMID:41073792 is not cached here and should be reviewed before proposing a viral-entry
  process row.
