# MAT2A review notes

## 2026-12-23 review (AI, mTORC1 regulators batch)

Sources read:
- `MAT2A-uniprot.txt` (P31153): function, catalytic activity, cofactors, subunit, interactions, METTL16 3'UTR regulation.
- Cached publications: PMID:25075345 (MAT(alpha2)4(beta)2 structure; full text), PMID:23189196 (alpha2/beta hetero-trimer,
  NADP+; full text), PMID:10644686 and PMID:7665609 (abstract only; recombinant MAT2B and MAT2A), PMID:25900080 (PARTICLE
  lncRNA; abstract only), PMID:38006878 (PRMT1-SAMTOR methionine sensing; full text), PMID:37917677 (MAT1A vs MAT2A
  formaldehyde sensitivity; cited for active MAT2A dimer, at HEAD). Interactome screens (PMID:25416956, 28514442,
  32296183, 32814053, 33961781, 40205054) noted only as sources of protein-binding rows.
- Related review at HEAD: MAT1A (paralog; same core-function shape). No MAT2B review at HEAD.
- No PubMed searches beyond the cached set; no deep-research file.

Decisions:
- MAT activity (7 rows), SAM biosynthetic process (5), MAT complex (5), cytosol (IBA, TAS), ATP binding ACCEPT.
- 27 bare protein binding rows REMOVE (MAT2B x4, MAT1A x4, 19 screen partners).
- Identical protein binding, protein hexamerization, heterooligomerization, nucleus KEEP_AS_NON_CORE; protein complex
  oligomerization (ARBA) TOO_GENERAL.
- Cellular response to methionine and positive regulation of TORC1 signaling (PMID:38006878) KEEP_AS_NON_CORE: MAT2A
  produces the SAM signal sensed by SAMTOR/PRMT1; its effect on mTORC1 is indirect.

Unresolved: Reactome R-HSA-5603114 title not cached at HEAD (reactome.org blocked), left as TODO; the row's cytosol claim
is accepted on other evidence. PMID:25900080 nucleus/activity data not visible in the abstract; curator deferred to.

Limits: PANTHER tree unavailable; IBA rows all accepted.
