# GMPR curation notes

- `just fetch-gene LEIDO GMPR` created the E9BDA8 review seed, UniProt record, GOA file, and 12 seeded GOA rows. The fetch also cached PMID:7159467 as a new abstract-only publication.
- `just deep-research-falcon LEIDO GMPR --fallback perplexity-lite` did not produce provider research: Falcon was unavailable and the fallback Perplexity provider could not run without `agentapi`. I recorded the manual synthesis in `GMPR-deep-research-manual.md`.
- `just fetch-gene-pmids LEIDO GMPR` confirmed that the only seeded PMID, 7159467, was already cached. `just mod-description-deep-research LEIDO GMPR` skipped because LEIDO has no configured MOD-description provider.
- PTHR11911 already has a family review that distinguishes the IMPDH subfamilies from the GMP reductase SF122 subfamily. The seeded `GO:0003938` IMP dehydrogenase activity and `GO:0006183` GTP biosynthetic process rows therefore over-propagate IMPDH biology onto L. donovani GMPR, which sits in SF122 and directly reduces GMP to IMP.
- PTHR11911 has PAINT IBDs for cytoplasm, IMP dehydrogenase activity and GTP biosynthetic process, but the family review correctly scopes the two IMPDH catalytic/process IBDs away from SF122. It has no GO:0003920 GMP reductase IBD for SF122, so the family has no concrete accepted PAINT row that would propagate a missing GO-Central IBA to L. donovani GMPR.
