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
  TERF1-TINF2-ACD-POT1 arm of shelterin and contributes cis negative feedback
  on telomerase access to chromosome ends.
- The Reactome-derived nucleoplasm TAS rows were left `UNDECIDED`: the cached
  Reactome event files have telomere-related titles but not enough local
  participant and compartment detail to confirm that TERF1 should be curated
  to the soluble nucleoplasm rather than chromosome, telomeric repeat region.
- TERF1 has 115 bare `GO:0005515` protein-binding rows. They were kept as
  distinct row reviews with their original `WITH/FROM` partners, and row-level
  reasons remove the generic protein-binding term rather than collapsing the
  interaction evidence into one entry.
- The 2010 YFP/BiFC genome-wide telomere-interactome paper (`PMID:21044950`)
  was treated as a high-throughput screen: its TERF1 interaction rows are
  receipts for observed proximity, but they need independent secondary
  validation before any partner-specific molecular function is proposed.
