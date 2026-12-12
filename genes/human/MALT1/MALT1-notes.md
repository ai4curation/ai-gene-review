# MALT1 curation notes

## 2026-12-10

- Deep research could not be generated in this runtime: `deep-research-falcon` reported
  only the `claude_code` provider as available, and the `perplexity-lite` fallback was
  unavailable too. This review was therefore built from the fetched UniProt and GOA
  records, the cached MALT1 primary papers, Reactome CBM pathway events, and the local
  PANTHER 19 phylogenetic extraction.
- The core MALT1 functions are its cytosolic CARD-BCL10-MALT1 scaffold role downstream of
  CARD11, CARD9 and CARD14, and its caspase-like cysteine endopeptidase activity after CBM
  assembly. PMID:15125833 supports TRAF6 and TAK1 as intermediates linking BCL10/MALT1 to
  IKK in T cells; PMID:18223652 supports direct A20 cleavage by MALT1; PMID:31133753
  supports N4BP1 cleavage in activated CD4-positive T cells.
- The two `GO:0004842` ubiquitin-protein transferase activity rows were removed rather than
  kept as non-core activity. PMID:15125833 supports TRAF6 as the E3 ligase whose activity
  is induced by MALT1 oligomers; PMID:14695475 supports a paracaspase requirement for
  BCL10-induced NEMO ubiquitination, but not intrinsic ubiquitin transfer by MALT1.
- MALT1 has several supported peripheral roles: nuclear shuttling and BCL10 export
  (PMID:16123224), the Dectin-1 MALT1-caspase-8/ASC branch that promotes IL1B production
  and pro-IL1B processing (PMID:22267217), and CARD14-dependent keratinocyte NF-kappaB
  activation (PMID:27071417). These support KEEP_AS_NON_CORE or pathway-specific rows but
  were kept out of the compact core-functions block.
