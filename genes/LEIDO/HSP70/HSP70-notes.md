# HSP70 curation notes

## 2026-12-08

- Seeded the review with `just fetch-gene LEIDO HSP70 --uniprot-id P17804` after the symbol-only UniProt query was rate-limited. The GOA seed contained two InterPro2GO rows, `GO:0005524` ATP binding and `GO:0016887` ATP hydrolysis activity, and no GO-Central IBA rows.
- `PMID:2163842` was not already present on `origin/main`, so it was cached with `just fetch-pmid 2163842`. `PMID:7646449` was newly cached as Leishmania expression/localization context; its PMCID exists, but PMC blocked the HTML fallback and the repository cache has the abstract only.
- `just deep-research-falcon LEIDO HSP70 --fallback perplexity-lite` could not produce a provider report because Falcon was unavailable and the Perplexity fallback was not registered in this runtime. I recorded a manual fallback in `HSP70-deep-research-manual.md`.
- Accepted both seeded ATPase-cycle rows and added `GO:0044183` protein folding chaperone from the curated PTHR19375 PAINT slice. The reviewed P17804 sequence is a full-length Hsp70, UniProt records its conserved Hsp70 ATPase and peptide-binding signatures, and the PAINT slice asserts ATP hydrolysis and protein folding chaperone activity at ancestral node PTN000452648 with no loss for either term.
- Candidate PAINT/GOA scope query: if L. donovani taxon 5661 were in GO-Central's IBA export scope, P17804 should receive the PTHR19375 ATP hydrolysis and protein folding chaperone rows. Treat the missing IBA as a zero-IBA taxon/export question, not as a disagreement with PAINT.
