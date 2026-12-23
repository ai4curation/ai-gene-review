# MC2R notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `MC2R-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `MC2R-goa.tsv`. Full text is cached for PMID:18077336,
  PMID:18840636, PMID:19151134, PMID:28298427 and PMID:39083597; the rest are abstract-only.
- Provider deep research was not available for this review, so there is no `MC2R-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `MC2R-phylo.yaml`. IBA rows were kept unless gene-specific evidence argued
  against them.
- Reactome was not reachable, so the five Reactome plasma membrane rows carry placeholder titles and a
  note; the location they support is established by the cached papers and UniProt.

## Open questions kept in review reasons

### GO:0007218 neuropeptide signaling pathway (IEA, GO_REF:0000108): accepted, with a caveat

This row is inferred from corticotropin receptor activity, which GO places under neuropeptide receptor
activity. ACTH reaches the adrenal cortex as a circulating pituitary hormone, not as a neuropeptide
released at a synapse, so the process label fits MC2R only because of how GO classifies the ACTH
receptor. The review accepts it as consistent with GO. For comparison, the same inferred row is
accepted for MC3R (whose hypothalamic ligands, the MSH peptides and AgRP, act as neuropeptides) and
kept as non-core for MC5R (mainly an alpha-MSH receptor in peripheral tissue). If GO ever moves
corticotropin receptor activity out from under neuropeptide receptor activity, this row should go.

### Other points

- No row is UNDECIDED.
- All ten bare protein binding rows were removed under the protein-binding policy. The MRAP and MRAP2
  partnerships behind some of them (PMID:18077336, PMID:19329486) are stated in the description
  and core function rather than as binding terms.
- GO:0007187 (TAS, PMID:9175632) was refined to adenylate cyclase-activating GPCR signalling
  (GO:0007189), since the paper measures ACTH-stimulated cAMP.
- The IBA cytoplasm row is kept as non-core: without MRAP the receptor stays in the endoplasmic
  reticulum, but it acts at the plasma membrane.
