# TERF1 review notes

## 2026-11-29

- PANTHER family `PTHR46734` contains a single reviewed human member, TERF1/`P54274`;
  the other entries are hamster TERF1, mouse Terf1, Schizosaccharomyces pombe
  teb1, and Yarrowia TAY1, so this family PR reviews only the human TERF1
  member.
- Perplexity was unavailable for this checkout (`Provider 'perplexity' not
  available. Available: claude_code`), so the review used manual primary-paper
  notes from the cached TERF1 references instead of a provider-generated
  deep-research file.
- The core function is TERF1 homodimer binding to duplex TTAGGG repeat arrays
  through its TRFH and Myb/SANT domains within shelterin; this anchors the
  TERF1-TINF2-ACD-POT1 arm of shelterin, contributes cis negative feedback on
  telomerase access to chromosome ends, and supports efficient semiconservative
  replication through telomeric repeat tracts.
- Sfeir et al. (`PMID:19596237`) showed by conditional mouse Trf1 deletion and
  single-molecule analysis that TRF1 promotes efficient TTAGGG-repeat replication
  and prevents fork stalling, while Martinez et al. (`PMID:19679647`) independently
  found TRF1-deleted mouse cells accumulate telomere damage and multitelomeric
  signals associated with fragile-site breakage.
- The Reactome-derived nucleoplasm TAS rows were kept as `KEEP_AS_NON_CORE` based
  on direct GNL3L/TRF1 evidence for a soluble nucleoplasmic TRF1 pool. The
  telomeric repeat region remains TERF1's core site; the broad nucleoplasm rows
  now simply record the pre-telomeric or exchangeable nucleoplasmic pool.
- TERF1 has 115 bare `GO:0005515` protein-binding rows. They were kept as
  distinct row reviews with their original `WITH/FROM` partners, and row-level
  reasons remove the generic protein-binding term rather than collapsing the
  interaction evidence into one entry.
- The 2010 YFP/BiFC genome-wide telomere-interactome paper (`PMID:21044950`)
  was treated as a high-throughput screen: its TERF1 interaction rows are
  receipts for observed proximity, but they need independent secondary
  validation before any partner-specific molecular function is proposed.
