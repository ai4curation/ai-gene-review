# eIF5A curation notes

## 2026-12-06

- `just fetch-gene LEIDO eIF5A --uniprot-id A4GVE9` created the review seed, the UniProt and GOA files, and cached the new PMID:19880510 abstract from the seeded GOA row.
- `just deep-research LEIDO eIF5A --provider perplexity --fallback perplexity-lite --timeout 300` failed before producing a provider report: the primary provider could not find `templates/gene_research_go_focused.md`, and the fallback reported that `agentapi` was unavailable. I recorded the manual synthesis in `eIF5A-deep-research-manual.md` instead of creating a fake provider file.
- I checked the existing Git publication cache before fetching additional PMIDs. PMID:22438895 and PMID:24909104 were absent, so I cached them as new eIF5A-supporting publications.

## Evidence synthesis

- Chawla et al. 2010 showed that recombinant L. donovani DHS34 catalyzes deoxyhypusine synthesis and that intact Leishmania parasites hypusinate eIF5A in vivo. The row for `GO:0008612` peptidyl-hypusine biosynthetic process is therefore true for eIF5A as the modified substrate, but kept non-core because eIF5A does not catalyze its own post-translational modification.
- Chawla et al. 2012 characterized L. donovani DOHH and showed that the parasite enzyme hydroxylates deoxyhypusinated eIF5A. Together with DHS34, this establishes the complete parasite hypusine pathway upstream of mature eIF5A.
- Singh et al. 2014 directly characterized L. donovani eIF5A and localized a GFP-eIF5A fusion to cytoplasm with support from subcellular fractionation. The publication cache is abstract-only, and the abstract does not distinguish cytosol from ribosome-bound cytoplasmic pools, so the two existing cytoplasm rows are retained as non-core rather than modified to a narrower location.
- Manual PubMed and local-cache searches found L. donovani papers on eIF5A hypusination, LdDOHH, and Ld eIF5A cloning/localization, but no L. donovani paper that measured standalone RNA binding by eIF5A or mapped Ld eIF5A to a non-translation pathway.
- Candidate IBA scope query, not an asserted PAINT/GOA defect: PTHR11673 has PAINT IBD rows for `GO:0003746` translation elongation factor activity and `GO:0006414` translational elongation at PTN000186902, and A4GVE9 is in the reviewed PTHR11673 member table, but no GO-Central IBA row was exported for this L. donovani accession. Check whether A4GVE9 and taxon 5661 are in scope for GO-Central IBA export before filing any upstream PAINT/GOA request.
- After the first pre-review and AI review, changed the broad `GO:0003723` RNA-binding row from `MARK_AS_OVER_ANNOTATED` to `KEEP_AS_NON_CORE` because family eIF5A RNA binding is experimentally real even though the informative Ld eIF5A function is ribosome-associated elongation. Rewrote the `GO:0008612` reason to justify substrate participation through the Lys53 residue that becomes hypusine, the mature product remaining part of eIF5A, and A4GVE9's experimentally supported `MOD_RES 53` feature. Replaced the standalone description with biology-only wording and added UniProt CC:FUNCTION, T. brucei Q387H6 PAINT seed, and translation-termination/RQC follow-up support.
