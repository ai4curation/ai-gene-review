# cwn-2 review notes (2026-12-31, DRAFT)

Accession P34889 (reviewed, 360 aa, Wnt5-like).
Fetch: 60 GOA annotations fetched, 59 seeded (fetch deduplicates);
QuickGO total 60 for UniProtKB:P34889, matching the fetched count.
Reviewed 59 plus 1 NEW (GO:0035567 non-canonical) = 60 rows.
WormBase MOD description fetched; broadly accurate, assessed in
reference_review. Added references PMID:25917219 (ALM polarity)
and PMID:17942487 (binding assay).

## Branch / binding honesty
- Core: frizzled binding (IBA PTN000246517 + ISS, MIG-1/CFZ-2
  genetics), extracellular region, Wnt signaling + non-canonical
  NEW (CAM-1/Ror nerve-ring signaling, PMID:19855022;
  beta-catenin-independent ALM polarity, PMID:25917219).
- Canonical IBA KEEP_AS_NON_CORE, not ACCEPT: defining roles are
  Ror/non-canonical, canonical involvement only redundant
  (vulval/seam). Flagged judgement call against ACCEPT; not
  removed because redundant canonical-context roles are real.
- Direct binding: Green et al. PMID:17942487 full text + Table S3
  checked. CWN-2 did NOT bind CAM-1 CRD in vitro (negative
  control), so no ROR-binding row is proposed despite CAM-1 being
  its genetic receptor; Frizzled CRD signals weak and unclaimed.
- ISS rows citing PMID:7553861 (lin-44 paper) flagged with
  PROBABLE WRONG_REFERENCE CHECK defects, candidate PMID:8510930.
- No IBA REMOVE/MODIFY, so `just phylo` not run.
