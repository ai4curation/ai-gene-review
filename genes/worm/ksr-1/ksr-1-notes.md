# ksr-1 review notes (2026-12-31, DRAFT; evidence rework 2027-01-01)

Accession G5EFD2. 18 rows reviewed. Tallies: {'ACCEPT': 5, 'KEEP_AS_NON_CORE': 8, 'NEW': 1, 'REMOVE': 4}.

Core: MAP-kinase scaffold activity that assembles Raf/MEK/ERK signaling complexes and positively regulates LET-60/Ras signaling; phosphotransfer by KSR-1 itself is not required.

Key provenance (verbatim, checked against the cached source in this PR or on main; abstract-only where the cache is abstract-only):
- [source: PMID:10409742 "both of the kinase-dead transgenes, KSR-1 K503M and KSR-1 D618A, retained complementing activity comparable to that of wild-type KSR-1"]
- [source: PMID:8521514 "Our genetic analysis showed ksr-1 positively mediates Ras signaling"]
- [source: PMID:15268855 "an extracellular signal-regulated kinase (ERK) mitogen-activated protein (MAP) kinase cascade mediates tail swelling and protects C. elegans from severe constipation"]

Evidence rework (2027-01-01, addressing both claude-review verdicts): every row's supported_by was regrounded with a row-matched verbatim quote for that row's term and direction, replacing the one-quote-per-gene boilerplate; references not quoted anywhere are marked UNVERIFIED; WormBase MOD description assessed in reference_review; phylo (PANTHER 19.0) quoted where an IBA is overruled.

UniProt FUNCTION still calls KSR-1 a serine/threonine-protein kinase while its CAUTION line says the kinase may be catalytically inactive; the review follows the kinase-dead complementation evidence over the FUNCTION label.
