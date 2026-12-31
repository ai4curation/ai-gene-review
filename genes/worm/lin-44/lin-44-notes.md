# lin-44 review notes (2026-12-31, DRAFT)

Accession Q27886 (reviewed, 348 aa, Wnt7-like, signal peptide 1-25).
Fetch: 45 GOA annotations fetched, 44 seeded (fetch deduplicates);
QuickGO total 45 for UniProtKB:Q27886, matching the fetched count.
Reviewed 44 rows, no NEW row.
WormBase MOD description fetched; accurate but dated (omits DA9,
PQR, linker-cell-death roles), assessed in reference_review.
Added references PMID:17719547 (DA9/LIN-17), PMID:15369677 (P7.p
LIN-17/LIN-18) and PMID:17942487 (binding assay) beyond GOA refs.

## Branch / binding honesty
- Core: frizzled binding (IBA PTN000246517 + ISS from Wingless,
  LIN-17 genetics in DA9/PQR), extracellular region, Wnt signaling
  + canonical ACCEPT on IBA plus POP-1-asymmetry genetics (no IMP
  canonical row in GOA; flagged judgement call).
- No non-canonical NEW: DA9 synapse inhibition may be
  beta-catenin-independent, but PMID:17719547 is abstract-only in
  cache and its abstract does not establish that. Recorded as a
  suggested question instead of asserting from reviews.
- Direct binding: Green et al. PMID:17942487 full text + Table S3
  checked. LIN-44 did not bind CAM-1 CRD (consistent with no IPI
  row); Frizzled CRD signals weak (<2-fold) and unclaimed.
- Cytokine activity and ARBA duplicate-term rows KEEP_AS_NON_CORE
  for consistency with experimental counterparts. No IBA
  REMOVE/MODIFY, so `just phylo` not run.
