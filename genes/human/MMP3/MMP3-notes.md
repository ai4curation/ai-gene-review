- 2026-11-29: Provider deep research was unavailable for the MMP PTHR10201
  split; `just deep-research-falcon human MMP2 --fallback perplexity-lite`
  reported only `claude_code` as available and wrote no provider-branded
  research file. Continue this review from the fetched UniProt and GOA records,
  GOA-seeded publication cache, Reactome records, PTHR10201 PAINT files, and
  manually fetched primary PMIDs.
- 2026-11-29: MMP3 is a broad stromelysin that cleaves ECM proteins and can
  activate other MMP zymogens. Reactome directly places it upstream of proMMP7
  and proMMP13 activation, while the cached PMID:9573338 abstract covers only
  C. elegans MMPs and leaves the human MMP3 IDA metallopeptidase row
  unresolved.

- 2026-11-29: The cached PMID:9573338 abstract still does not expose the exact human MMP3 assay for the GO:0008237 IDA row, but this broad parent term is true at the gene level because accepted GO:0004222 metalloendopeptidase rows entail it; the row is therefore TOO_GENERAL rather than UNDECIDED.
