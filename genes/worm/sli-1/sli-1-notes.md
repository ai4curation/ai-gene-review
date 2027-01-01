# sli-1 review notes (2026-12-31, DRAFT; evidence rework 2027-01-01)

Accession Q19019. 17 rows reviewed. Tallies: {'ACCEPT': 5, 'KEEP_AS_NON_CORE': 6, 'REMOVE': 3, 'TOO_GENERAL': 2, 'MARK_AS_OVER_ANNOTATED': 1}.

Core: Cbl E3 ubiquitin ligase activity negatively regulating LET-23/EGFR signaling upstream of LET-60/Ras.

Key provenance (verbatim, checked against the cached source in this PR or on main; abstract-only where the cache is abstract-only):
- [source: PMID:7789760 "sli-1 mutations suppress four of five phenotypes associated with hypomorphic alleles of let-23 but do not suppress let-23 null alleles"]
- [source: PMID:7789760 "We propose that sli-1 is a negative regulator that acts at or near the LET-23-mediated step of the vulval induction pathway"]

Evidence rework (2027-01-01, addressing both claude-review verdicts): every row's supported_by was regrounded with a row-matched verbatim quote for that row's term and direction, replacing the one-quote-per-gene boilerplate; references not quoted anywhere are marked UNVERIFIED; WormBase MOD description assessed in reference_review; phylo (PANTHER 19.0) quoted where an IBA is overruled.

Membrane raft is MARK_AS_OVER_ANNOTATED: the single seed is mouse Cbl in PTHR23007:SF5, the PTHR23007 family review scopes GO:0045121 SUBFAMILY_ONLY to SF5, and sli-1 is in SF11 with no branch-specific raft evidence; keeping it was the family/gene cross-check SCOPE_VIOLATION that failed CI on this PR.
