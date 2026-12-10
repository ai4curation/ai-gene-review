# RAC-A notes

## 2026-12-10

- Started a content-only review for *Leishmania donovani* RAC-A from
  UniProtKB:Q27675 on the fresh-main branch
  `cmungall/aigr-ros-tritryp-leido-raca-20261210`.
- `just fetch-gene LEIDO Q27675` seeded five GOA rows: adenylate cyclase
  activity by UniProt EC/Rhea, two plasma membrane rows by UniProt SubCell and
  ISS from UniProtKB:Q99280, and two InterPro2GO rows for cyclic nucleotide
  biosynthesis and intracellular signal transduction from the broad
  adenylyl/guanylyl cyclase signature IPR001054.
- `just fetch-gene-pmids LEIDO Q27675` found no PMIDs in the GOA seed. PMID
  7615561 and PMID 28268199 were already cached from the RAC-B review, so this
  review reused them without rewriting `publications/`.
- The automated Falcon/Perplexity deep-research providers were unavailable in
  this runtime, so I wrote `Q27675-deep-research-manual.md` from the cached
  Sanchez et al. and Biswas et al. abstracts and the UniProt record.
- Sanchez et al. showed that RAC-A, unlike RAC-B, has adenylate cyclase
  activity when expressed in *Xenopus* oocytes. Biswas et al. later identified
  LdRAC-A as the major cAMP generator under phagolysosome-like conditions, so
  the review accepts adenylate cyclase activity and cyclic nucleotide
  biosynthesis and adds the narrower cAMP biosynthetic process.
- Candidate PAINT/GOA scope query, not an asserted PAINT defect: Q27675 is in
  PTHR43081:SF1 and has no GO-Central IBA rows in the seeded L. donovani GOA
  snapshot; PTHR43081 should be checked for a PAINT node that can propagate
  adenylate cyclase activity and cAMP biosynthesis to Leishmania RAC-A-like
  branches while avoiding inactive RAC-B-like paralogs.
