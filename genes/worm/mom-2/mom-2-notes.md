# mom-2 review notes (2026-12-31, DRAFT)

Accession Q10459 (reviewed, 362 aa, Wnt5-like, signal peptide 1-24).
Fetch: 42 GOA annotations fetched and seeded; QuickGO total 42 for
UniProtKB:Q10459, exact match. Reviewed 42 plus 1 NEW
(GO:0035567 non-canonical Wnt signaling) = 43 rows.
WormBase MOD description fetched (`mom-2-deep-research-wormbase.md`);
accurate but dated, assessed in reference_review.

## Branch / binding honesty
- Core: frizzled binding (IBA PTN000246517 + ISS, MOM-5 genetics),
  extracellular region, Wnt signaling + canonical (IMP endoderm via
  WRM-1/POP-1, divergent Wnt/beta-catenin asymmetry variant) +
  non-canonical NEW (ABar spindle positioning requires MOM-2/GSK-3
  but not WRM-1/POP-1, PMID:20126385 full text).
- Direct binding: Green et al. PMID:17942487 full text + Table S3
  checked. CAM-1 CRD binds MOM-2 (with CWN-1/EGL-20) in vitro, hence
  MODIFY receptor tyrosine kinase binding IPI -> GO:0005115 ROR
  binding. Frizzled CRD signals in the same assay were weak
  (<2-fold) and unclaimed; not used as direct support.
- Cytokine activity IBA KEEP_AS_NON_CORE, as in egl-20. No IBA
  REMOVE/MODIFY, so `just phylo` not run; no PANTHER release cache.
- Positive regulation of motor neuron migration IGI carries a
  FIND_SUPPORT full-text request (abstract attributes promotion to
  MIG-1), mirroring egl-20.
