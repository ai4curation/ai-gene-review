# mpk-2 review notes (2026-12-31, DRAFT; evidence rework 2027-01-01)

Accession H2KYF8. 14 rows reviewed. Tallies: {'KEEP_AS_NON_CORE': 10, 'TOO_GENERAL': 4}.

Core: none asserted (no core_functions entry; the gap is recorded under top-level knowledge_gaps). No core molecular function or process is asserted for MPK-2: it is a predicted MAP kinase by homology with no established substrate, activator, localization or phenotype in C. elegans, and every annotation row is non-core, too general, or a prediction. Asserting GO:0004707/GO:0000165 as core would contradict those rows.

Key provenance (verbatim, checked against the cached source in this PR or on main; abstract-only where the cache is abstract-only):
- [source: file:worm/mpk-2/mpk-2-deep-research-wormbase.md "by homology, MPK-2 is predicted to function as a serine/threonine kinase"]
- [source: file:worm/mpk-2/mpk-2-deep-research-wormbase.md "the precise role of MPK-2 in C. elegans development and/or behavior is not yet known"]

Evidence rework (2027-01-01, addressing both claude-review verdicts): every row's supported_by was regrounded with a row-matched verbatim quote for that row's term and direction, replacing the one-quote-per-gene boilerplate; references not quoted anywhere are marked UNVERIFIED; WormBase MOD description assessed in reference_review; phylo (PANTHER 19.0) quoted where an IBA is overruled.

No core MF/process is asserted and MPK-2 has no module annoton; nucleus is KEEP_AS_NON_CORE (conserved ERK behaviour, 17 seeds in mpk-2's branch), not over-annotated on absence of worm evidence.
