# lip-1 review notes (2026-12-31, DRAFT; evidence rework 2027-01-01)

Accession V6CIV8. 44 rows reviewed. Tallies: {'ACCEPT': 8, 'KEEP_AS_NON_CORE': 25, 'MODIFY': 9, 'REMOVE': 1, 'TOO_GENERAL': 1}.

Core: Dual-specificity MAP kinase phosphatase activity that dephosphorylates MPK-1/ERK and negatively regulates Ras/MAPK signaling.

Key provenance (verbatim, checked against the cached source in this PR or on main; abstract-only where the cache is abstract-only):
- [source: PMID:11161219 "LIN-12/NOTCH up-regulates lip-1 transcription in P5.p and P7.p where LIP-1 inactivates the MAP kinase to inhibit primary fate specification"]
- [source: PMID:28135265 "DEP-1 and LIP-1 block EGFR/RAS/MAPK signaling in the 2° VPCs by de-phosphorylating the EGFR and MAPK, respectively"]
- [source: PMID:12169634 "the MAPK phosphatase LIP-1 dephosphorylates MAPK as germ cells exit pachytene"]

Evidence rework (2027-01-01, addressing both claude-review verdicts): every row's supported_by was regrounded with a row-matched verbatim quote for that row's term and direction, replacing the one-quote-per-gene boilerplate; references not quoted anywhere are marked UNVERIFIED; WormBase MOD description assessed in reference_review; phylo (PANTHER 19.0) quoted where an IBA is overruled.

The PMID:28135265 IGI sign flip is argued from that paper itself (2-degree fate transformation in dep-1;lip-1) plus Berset et al. PMID:11161219, not from the germline paper.
