# GEN1 curation notes

- `just deep-research human GEN1 --provider perplexity` was unavailable in this
  checkout because Rosalind currently exposes only the `claude_code` provider. I
  completed the review from the cached UniProt/GOA inputs, `GEN1-phylo.yaml`,
  the PTHR11081 family data, Reactome, and the six cached primary publications.
- Core role: GEN1 is a Rad2/XPG-family structure-selective endonuclease whose
  C-terminal nuclear export signal keeps it primarily cytoplasmic until nuclear
  envelope breakdown gives it access to mitotic Holliday junctions.
  PMID:26578604 purified full-length human GEN1 and showed coordinated
  nick/counter-nick cleavage of Holliday junctions with dimerization on the
  junction. PMID:26682650 solved a GEN1-HJ DNA structure and validated the
  chromodomain as an additional DNA interaction site. PMID:28049850 showed GEN1
  can cleave large recombination intermediates containing single or double
  Holliday junctions.
- Cellular HJ resolution: PMID:24080495 showed synthetic lethality of GEN1 with
  the SLX4-associated nuclease system when BLM was absent, supporting an in vivo
  GEN1 role in resolving recombination intermediates.
- Centrosome role: PMID:23166748 directly supports centrosomal GEN1 and a
  noncatalytic contribution to preventing centrosome hyper-amplification. I kept
  the centrosome localization and centrosome-duplication process as non-core.
- PMID:23108668 is abstract-only in the local cache. Its abstract supports GEN1
  acting with XRCC3 at the Holliday-junction resolution stage, but it attributes
  the centrosome defects and spindle assembly checkpoint persistence to XRCC3
  knockdown. I kept the centrosome-duplication row by comparison with
  PMID:23166748 and left the spindle-checkpoint row from PMID:23108668
  `UNDECIDED` rather than overrule a curator from an incomplete article.
- GO:0031297 replication fork processing appears to trace to PMID:26578604
  cleavage of a synthetic replication-fork-shaped DNA substrate by purified
  GEN1. I treated the source and PAINT transfer as over-annotation because the
  assay shows a side substrate activity, not cellular participation in
  replication fork processing.
