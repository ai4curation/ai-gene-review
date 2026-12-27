# RAC-B notes

## 2026-12-10

- Started a content-only review for *Leishmania donovani* RAC-B from
  UniProtKB:Q25263 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-racb-20261210`.
- `just fetch-gene LEIDO RAC-B` seeded five GOA rows: adenylate cyclase
  activity by UniProt EC/Rhea, two plasma membrane rows by UniProt SubCell and
  ISS from RAC-A/Q99280, and two InterPro2GO rows for cyclic nucleotide
  biosynthesis and intracellular signal transduction from the broad
  adenylyl/guanylyl cyclase signature IPR001054.
- `just fetch-gene-pmids LEIDO RAC-B` found no PMIDs in the GOA seed; I fetched
  PMID:7615561 from the UniProt reference list and PMID:28268199 for the later
  RAC-A/RAC-B cAMP-homeostasis comparison.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `RAC-B-deep-research-manual.md` from the cached
  Sanchez et al. and Biswas et al. abstracts and the UniProt record.
- Sanchez et al. found no detectable RAC-B adenylate cyclase activity in
  *Xenopus* oocytes but found that RAC-B reduced RAC-A adenylate cyclase
  activity in co-expression; the review therefore marks direct RAC-B cyclic
  nucleotide synthesis as over-annotated and proposes only negative regulation
  of RAC-A adenylate cyclase activity.
- Candidate PAINT/GOA scope query, not an asserted PAINT defect: Q25263 is in
  PTHR43081:SF1 and has no GO-Central IBA rows in the seeded L. donovani GOA
  snapshot; any PTHR43081 adenylate-cyclase propagation to Leishmania
  RAC-B-like sequences should be checked against the direct Sanchez et al.
  report that RAC-B lacks detectable standalone catalytic activity but
  negatively regulates RAC-A in co-expression.
