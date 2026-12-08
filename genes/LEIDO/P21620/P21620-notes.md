# P21620 curation notes

## 2026-12-08

- Seeded the review with `just fetch-gene LEIDO P21620 --uniprot-id P21620`.
  The GOA seed contained ten IEA rows, including exact IMP dehydrogenase,
  GTP/GMP biosynthesis, glycosome, and broad parent annotations.
- Provider deep research was unavailable for this gene: the OpenAI provider and
  Perplexity-lite fallback were not registered in this runtime. I recorded the
  manual fallback in `P21620-deep-research-manual.md`.
- `PMID:1671039` and `PMID:17173987` were absent from the sparse checkout and
  not tracked on `HEAD`, so they were cached with `just fetch-pmid`; both caches
  are abstract-only.
- Accepted the exact `GO:0003938` IMP dehydrogenase activity row, the
  `GO:0006177` GMP and `GO:0006183` GTP biosynthetic-process rows, and the
  directly supported `GO:0020015` glycosome row. The generic catalytic,
  oxidoreductase, nucleotide-binding, and purine-nucleotide biosynthesis rows
  are too general, and the generic metal-binding row should be refined to
  potassium ion binding.
- Candidate PAINT/GOA scope query: if L. donovani taxon 5661 were in
  GO-Central's IBA export scope, P21620 should receive the PTHR11911
  PTN000226903 IMP dehydrogenase activity and GTP biosynthetic process rows.
