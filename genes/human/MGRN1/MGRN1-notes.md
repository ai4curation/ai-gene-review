# MGRN1 notes

Reviewed 2026-12-19 as part of the melanocortin GO-CAM batch (projects/GOCAM_MODULE_ALIGNMENT).

## Sources and limits

- Every GOA row was reviewed against `MGRN1-uniprot.txt` and the publications cached under
  `publications/` for the PMIDs in `MGRN1-goa.tsv`, plus PMID:16638826 for the feeding phenotype. The two papers that carry most of the
  gene-specific evidence, PMID:17229889 (TSG101 monoubiquitination, endosome-to-lysosome transport)
  and PMID:19737927 (MC1R and MC4R attenuation), are abstract-only in the cache. PMID:25416956 and
  PMID:37219487 are full text but are large interaction screens that do not discuss MGRN1.
- UniProt's statements on the MMM complex and SMO, alpha-tubulin ubiquitination, nuclear translocation
  with ATF3, and aggregate autophagy rest on papers that are not cached; they were used only as UniProt
  statements, and the MC1R/MC4R ubiquitination through ATRN and ATRNL1 is by similarity to mouse.
- Provider deep research was not available for this review, so there is no `MGRN1-deep-research-*.md`.
- The PANTHER release could not be fetched (PANTHER data hosts are blocked here), so `just phylo` was
  not run and there is no `MGRN1-phylo.yaml`. IBA rows were kept unless gene-specific evidence argued
  against them; the IBA smoothened signaling row was refined to the negative-regulation term without
  checking where the PAINT node sits.

## Open questions kept in review reasons

### GO:0032100 positive regulation of appetite (IC, PMID:19737927): kept as non-core

The curator inferred an organism-level behaviour from a cell result: MGRN1 lowers MC4R cAMP output,
and MC4R signalling restrains food intake. The review first left this row undecided for want of
feeding data, then kept it as non-core once PMID:16638826 (Phan et al., abstract-only in the cache)
was found: the hypomorphic mahoganoid allele suppresses the obesity of lethal yellow (Ay) mice by
cutting food intake, but has no effect on intake in Mc4r-null mice and does not change body weight on
a high-fat diet. Normal MGRN1 therefore promotes eating only where agouti signalling opposes MC4R.
Still open: whether the effect holds outside that genetic background, and whether it runs through
receptor ubiquitination or sequestering.

### How MGRN1 dampens melanocortin receptors

PMID:19737927 explains the effect as MGRN1 competing with Galpha(s) for the receptors, which is behind
the protein sequestering activity rows. UniProt marks that mechanism as disputed because later mouse
work has MGRN1 ubiquitinating MC1R and MC4R through ATRN and ATRNL1. The review keeps sequestering as
non-core and puts the melanocortin role on receptor binding (MC1R and MC4R binding terms replacing bare
protein binding) and on negative regulation of adenylate cyclase-activating GPCR signalling. If the
ubiquitination mechanism is confirmed in human cells, the sequestering rows could be reconsidered.

### Other points

- The three ubiquitin-protein transferase rows were refined to ubiquitin protein ligase activity
  (GO:0061630), since MGRN1 is a RING E3 with UBE2D1 as its E2.
- The exosome row (HDA, PMID:19056867) is marked as over-annotated: one detection in a urinary exosome
  proteome, with no exosomal function shown.
