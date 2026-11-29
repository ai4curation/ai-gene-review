- 2026-11-29: Provider deep research was unavailable for the MMP PTHR10201
  split; `just deep-research-falcon human MMP2 --fallback perplexity-lite`
  reported only `claude_code` as available and wrote no provider-branded
  research file. Continue this review from the fetched UniProt and GOA records,
  GOA-seeded publication cache, Reactome records, PTHR10201 PAINT files, and
  manually fetched primary PMIDs.
- 2026-11-29: MMP7/matrilysin lacks the hemopexin domain present in MMP1/2/3
  and is not a native fibrillar collagenase; the PAINT collagen-catabolism
  propagation therefore overreaches to MMP7. Its better-supported non-matrix
  biology includes MMP zymogen activation in Reactome and MMP7/ADAM9-dependent
  HB-EGF precursor shedding in melanoma cells in PMID:23437250. The PMID:23533145
  exosome row is left unresolved because the cached full text has no MMP7 hit.
