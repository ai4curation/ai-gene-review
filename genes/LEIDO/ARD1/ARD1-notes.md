# ARD1 curation notes

## 2026-12-09

- Seeded the review with `just fetch-gene LEIDO ARD1`. The GOA seed contained
  three electronic rows: TreeGrafter rows for `GO:0004596`
  protein-N-terminal amino-acid acetyltransferase activity and `GO:0031416`
  NatB complex, plus an InterPro2GO row for the broad parent
  `GO:0016747` acyltransferase activity, transferring groups other than
  amino-acyl groups.
- `just fetch-gene-pmids LEIDO ARD1` found no GOA-cited PMIDs. The reviewed
  UniProt record cites PMID:8378337 for the original L. donovani ARD1
  nucleotide sequence, so that paper was cached manually; the cache is
  abstract-only and the abstract foregrounds LPG1, not ARD1 catalytic
  activity.
- `just deep-research-perplexity-lite LEIDO ARD1` could not run because the
  frozen runtime had only the `claude_code` provider, so the review uses
  `ARD1-deep-research-manual.md` rather than a fabricated provider report.
- Accepted the TreeGrafter NatB catalytic activity and NatB-complex rows. The
  PTHR45910 reviewed-member table places Q05885 in `PTHR45910:SF1`, the
  NAA20/NatB catalytic-subunit subfamily, and the PTHR45910 PAINT slice has
  matching `GO:0004596` and `GO:0031416` IBD rows at PTN000558099.
- Marked the InterPro2GO `GO:0016747` row `TOO_GENERAL`: IPR000182 supports a
  GNAT acetyltransferase domain, but the accepted PTHR45910/TreeGrafter row
  identifies the specific NatB N-terminal acetyltransferase function.
- Candidate PAINT/GOA scope query: PTHR45910 has PAINT IBD rows for
  `GO:0004596`, `GO:0031416` and `GO:0032956` at PTN000558099, and Q05885 is
  in the reviewed PTHR45910 member table, but no GO-Central IBA row was
  exported for this L. donovani accession. Check whether Q05885 and taxon 5661
  are in scope for GO-Central IBA export before filing any upstream PAINT/GOA
  request; the local PANTHER 19 tree did not place Q05885 as a leaf, so the
  exact inheritance path could not be verified.
- AI review round 1 asked that the final review carry two caveats that were
  only explicit in these notes: Q05885's legacy ARD1/NatA-like UniProt name
  conflicts with the PTHR45910:SF1 and IPR051646 NAA20/NatB signatures, and
  the GOA TreeGrafter node PTN000558159 is distinct from the fetched
  PTN000558099 PAINT IBD node.
- A UniProt REST query for L. donovani proteins in PTHR22767 found
  A0A3S7X316_LEIDO (`LdBPK_300540.1`), a putative NAA25/NatB auxiliary subunit
  in PTHR22767:SF3.
