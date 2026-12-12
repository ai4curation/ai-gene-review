# RPL30 curation notes

## 2026-12-12

- Seeded the review with `just fetch-gene LEIMA RPL30`. The GOA seed contained one InterPro2GO `GO:0003723` RNA binding row from `IPR039109`.
- `just fetch-gene-pmids LEIMA RPL30` found no GOA-cited PMIDs. The L. donovani 80S/cytosolic ribosome papers PMID:27752045 and PMID:29150609 were already cached and supplied the Leishmania large-subunit and cytosolic-ribosome context for the eL30 family call.
- `just deep-research LEIMA RPL30 --provider perplexity` failed because this frozen runtime exposes only the `claude_code` deep-research provider, so the review uses `RPL30-deep-research-manual.md` rather than a provider-authored report.
- Modified the broad `GO:0003723` RNA binding InterPro2GO row to `GO:0019843` rRNA binding because P39095 is a reviewed eukaryotic eL30/L30e-family ribosomal protein and eL30 is a structural protein of the Leishmania cytosolic LSU.
- Added `GO:0003735` structural constituent of ribosome, `GO:0022625` cytosolic large ribosomal subunit and `GO:0002181` cytoplasmic translation as homology-supported new rows from the reviewed eL30 family assignment and Leishmania cytosolic ribosome structures.
- Candidate PAINT/GOA scope query: PTHR11449 has PAINT IBD rows for `GO:0022625` cytosolic large ribosomal subunit, `GO:0003723` RNA binding and `GO:0003735` structural constituent of ribosome at PTN000154874, and P39095 is in the PTHR11449 reviewed-member table, but no GO-Central IBA row was exported for this L. major accession. Check whether P39095 and taxon 5664 are in scope for GO-Central IBA export before filing any upstream PAINT/GOA request; the local PANTHER 19 tree did not place P39095 as a leaf, so the exact inheritance path could not be verified.

## 2026-12-12 follow-up

- Addressed AI review feedback by removing the self-authored PAINT-slice statement from `GO:0022625` row support and no longer making `PTN000154874` load-bearing in the YAML. The candidate PTHR11449 PAINT/GOA lead remains in these notes because the PTHR11449 slice was generated locally but belongs to a shared `interpro/panther/` path outside this content PR.
- Added a machine-readable `GO:0003735` plus `GO:0022625` basis to the curator-authored `GO:0002181` IC row, strengthened the `GO:0019843` rationale around the L30/L7Ae fold, and recorded `reference_review` blocks on both ribosome-structure PMIDs.
