# DOHH curation notes

- `just fetch-gene LEIDO DOHH` created the D9IFD5 review seed, UniProt record and GOA rows. The GOA snapshot contains six rows: direct and electronic annotations to deoxyhypusine monooxygenase activity, peptidyl-hypusine biosynthetic process, direct iron ion binding, and a broad TreeGrafter oxidoreductase row.
- The existing publication cache already held PMID:22438895, so `just fetch-gene-pmids LEIDO DOHH` did not need to write or refresh a publication file.
- `just deep-research-falcon LEIDO DOHH --fallback perplexity-lite` could not generate a provider deep-research report in this checkout because the Falcon and Perplexity providers were unavailable. I recorded the manual synthesis in `DOHH-deep-research-manual.md` instead of creating a fabricated provider file.
- `just mod-description-deep-research LEIDO DOHH` had no LEIDO model-organism provider to run.
- Chawla et al. 2012 is the direct L. donovani DOHH characterization paper. It shows that recombinant LdDOHH hydroxylates eIF5A-deoxyhypusine, that the enzyme binds iron and needs iron for full activity, and that deleting the parasite-enriched insertion between the two HEAT-repeat domains strongly reduces activity.
- D9IFD5 is a PTHR12697:SF5 deoxyhypusine hydroxylase member. This checkout has a PTHR12697 reviewed-entry inventory and metadata, but no cached PAINT TSV from which to name an IBD node; I therefore treated the PANTHER-derived oxidoreductase row as a TreeGrafter specificity issue, not a GO-Central IBA propagation defect.
