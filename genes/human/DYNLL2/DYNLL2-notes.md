## Manual review notes

Perplexity-lite deep research was unavailable in this workspace, so this review used manual evidence
notes against the fetched GOA, UniProt, PANTHER phylogeny and publication cache.

- DYNLL2 is the human LC8-2 cytoplasmic light-chain paralog in `PTHR11886:SF113`. The PAINT
  `GO:0005868` and `GO:0045505` assertions are too deep at Eukaryota but remain safe for the
  DYNLL1/DYNLL2 cytoplasmic LC8 subfamilies reviewed here.
- Shin et al. support a contextual postsynaptic GKAP-DLC2 interaction at glutamatergic synapses; this
  was kept as non-core postsynaptic localization/scaffold biology rather than promoted over the
  conserved dynein light-chain role.
- PMID:36417862 is cached as abstract-only. Its abstract identifies mouse sperm RS1 composition using
  an Iqub deletion model, but does not directly verify human DYNLL2 as a radial-spoke or sperm-flagellum
  component, so the sperm radial-spoke rows were left `UNDECIDED`.
- Nevers et al. support a non-core ciliary pool from evolutionary ciliary proteomics; the evidence
  supports ciliary localization more directly than a ciliary transport process for DYNLL2.
- Bare `GO:0005515` interaction rows were removed under the repository protein-binding policy.
