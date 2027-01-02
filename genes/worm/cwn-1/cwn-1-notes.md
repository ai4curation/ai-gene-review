# cwn-1 review notes (2026-12-31, DRAFT)

Accession P34888 (reviewed, 372 aa, Wnt4-like, signal peptide 1-29).
Fetch: 55 GOA annotations fetched, 54 seeded (fetch deduplicates);
QuickGO total 55 for UniProtKB:P34888, matching the fetched count.
Reviewed 54 plus 1 NEW (GO:0035567 non-canonical) = 55 rows.
WormBase MOD description fetched; substantially dated (PAL-1/C
lineage framing, omits migration/ALM/CAM-1/vulval roles), assessed
in reference_review. Added reference PMID:25917219 (ALM polarity).

## Branch / binding honesty
- Core: frizzled binding (IBA PTN000246517 + ISS, MOM-5/CFZ-2
  genetics), extracellular region, Wnt signaling + canonical ACCEPT
  (IBA plus redundant vulval/seam canonical-context roles; no IMP
  canonical row, flagged judgement call) + non-canonical NEW
  (beta-catenin independent neuroblast division, PMID:19389360;
  ALM polarity, PMID:25917219).
- Direct binding: Green et al. PMID:17942487 full text + Table S3
  checked. CAM-1 CRD binds CWN-1 in vitro, hence MODIFY receptor
  tyrosine kinase binding IPI -> GO:0005115. Frizzled CRD signals
  weak (<2-fold) and unclaimed.
- ISS rows citing PMID:7553861 (lin-44 cloning paper) flagged with
  PROBABLE WRONG_REFERENCE CHECK source defects, candidate
  PMID:8510930; verdicts rest on IBA/genetics, not that reference.
- Cytoplasm/plasma membrane EXP+IEA rows KEEP_AS_NON_CORE per
  cytoplasm policy: producing-cell pool, extracellular region is
  the core site of action. No IBA REMOVE/MODIFY, phylo not run.
