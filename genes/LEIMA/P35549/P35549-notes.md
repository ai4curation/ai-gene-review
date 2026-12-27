# P35549 notes

## Literature and family evidence

- `just deep-research LEIMA P35549 --provider claude_code` failed because that
  provider spelling is invalid, `just deep-research LEIMA P35549 --provider
  claude-code` could not run because the Claude Code agent API was not
  available in this runtime, and the requested
  `just deep-research LEIMA P35549 --provider perplexity` fallback failed
  because the Perplexity provider is not installed in this runtime. I therefore
  reviewed the seeded GOA rows, the P35549 UniProt record, the cached
  abstractless PMID:7935615 PubMed record and the local PTHR10335 family files
  manually.
- PMID:7935615 is the only UniProt-cited L. major publication and the cache has
  PubMed metadata but no functional abstract. The review therefore treats it as
  a cloning/sequence record and relies on the curated UniProt record plus the
  local PTHR10335 PAINT/family review for conserved box C/D snoRNP evidence.
- P35549 maps to `PTHR10335:SF17`, the canonical non-FBLL1 fibrillarin branch in
  the local family review. The PTHR10335 family review treats RNA binding, rRNA
  methyltransferase activity, rRNA methylation and box C/D methylation guide
  snoRNP membership as family-wide. The same PAINT slice also contains
  `GO:0000494` box C/D sno(s)RNA 3'-end processing and `GO:0032040`
  small-subunit processome, but these ancillary process/complex terms are not
  needed for a compact L. major review with no gene-specific experiments. The
  histone H2AQ104 methyltransferase row is left unresolved until P35549 is
  tested on kinetoplastid histone H2A.

## PAINT scope

Candidate IBA scope query, not an asserted PAINT defect: P35549 is a reviewed
L. major PTHR10335:SF17 fibrillarin, and the PTHR10335 family review treats RNA
binding, rRNA methyltransferase activity, rRNA methylation and box C/D
methylation guide snoRNP complex as family-wide, but P35549 receives InterPro,
UniProtKB-SubCell and RHEA-backed GO_REF rows rather than GO-Central IBA rows.

`just paint-losses LEIMA P35549` reported no IRD or IKR loss on this gene's
lineage but could not check leaf-level losses because P35549 is not a leaf of
the cached PTHR10335 tree.
