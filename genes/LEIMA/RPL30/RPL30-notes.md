# RPL30 curation notes

## 2026-12-12

- Seeded the review with `just fetch-gene LEIMA RPL30`. The GOA seed contained one InterPro2GO `GO:0003723` RNA binding row from `IPR039109`.
- `just fetch-gene-pmids LEIMA RPL30` found no GOA-cited PMIDs. The L. donovani 80S/cytosolic ribosome papers PMID:27752045 and PMID:29150609 were already cached and supplied the Leishmania large-subunit and cytosolic-ribosome context for the eL30 family call.
- `just deep-research LEIMA RPL30 --provider perplexity` failed because this frozen runtime exposes only the `claude_code` deep-research provider, so the review uses `RPL30-deep-research-manual.md` rather than a provider-authored report.
- Modified the broad `GO:0003723` RNA binding InterPro2GO row to `GO:0019843` rRNA binding because P39095 is a reviewed eukaryotic eL30/L30e-family ribosomal protein and eL30 is a structural protein of the Leishmania cytosolic LSU.
- Added `GO:0003735` structural constituent of ribosome, `GO:0022625` cytosolic large ribosomal subunit and `GO:0002181` cytoplasmic translation as homology-supported new rows from the reviewed eL30 family assignment and Leishmania cytosolic ribosome structures.
- Candidate PAINT/GOA scope query: PTHR11449 has PAINT IBD rows for `GO:0022625` cytosolic large ribosomal subunit, `GO:0003723` RNA binding and `GO:0003735` structural constituent of ribosome at PTN000154874, and P39095 is in the PTHR11449 reviewed-member table, but no GO-Central IBA row was exported for this L. major accession. Check whether P39095 and taxon 5664 are in scope for GO-Central IBA export before filing any upstream PAINT/GOA request; the local PANTHER 19 tree did not place P39095 as a leaf, so the exact inheritance path could not be verified.
