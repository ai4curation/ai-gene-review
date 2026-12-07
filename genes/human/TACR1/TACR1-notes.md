# TACR1 manual notes

- `just deep-research-falcon human TACR1 --fallback perplexity-lite` failed in this
  checkout because the Falcon provider was unavailable and the fallback Perplexity
  provider was unavailable too. I therefore reviewed TACR1 manually from the cached
  GOA PMIDs, the UniProt record, the Reactome event summaries and the existing
  `interpro/panther/PTHR46925/PTHR46925-review.yaml` family review.
- Core function: TACR1/NK1R is the substance-P-preferring tachykinin class-A GPCR.
  Human cloning/expression data showed substance P binding and substance-P-induced
  phosphatidylinositol metabolism, and UniProt summarizes the ligand rank order as
  substance P > neurokinin A/substance K > neurokinin B/neuromedin-K from
  PMID:1718267.
- The direct activity rows to `GO:0016496` and `GO:0004995` should be kept. The
  InterPro row to generic `G protein-coupled receptor activity` is also true at
  that signature's level and should not be force-refined to a substance-P-specific
  term without row-local evidence.
- TACR1 can signal through Gq/PLC/calcium as its central tachykinin output, and
  PMID:11279104 also supports a Gs/cAMP-active receptor state in NK1R-Galpha(s)
  fusions. I treated adenylate-cyclase signaling as a real but secondary output.
- PMID:17437961 detected NK1, NK2 and NK3 receptor proteins in human spermatozoa
  and found that tachykinins increased progressive motility in an NK antagonist-
  sensitive way. The existing PTHR46925 family review treats the corresponding
  PAINT rows as weak but sound for human receptors, so the sperm-midpiece and
  sperm-motility rows are non-core, not removed.
- Most `GO_REF:0000107` rows on TACR1 are orthology transfers from rat or mouse
  phenotypes of NK1R stimulation or knockout: aggressive behavior, pain behavior,
  drinking/eating behavior, blood-pressure and smooth-muscle physiology, hormone
  responses and sensory responses. These are downstream organismal or tissue
  phenotypes rather than direct activities of the human receptor and are
  over-annotation-grade.
- `PMID:10611312`, cited on a PINC TAS plasma-membrane row, is the Rad/NM23 paper
  "Interaction of the Ras-related protein associated with diabetes rad and the
  putative tumor metastasis suppressor NM23 provides a novel mechanism of GTPase
  regulation." The plasma-membrane assertion is true for TACR1, but that PMID is
  the wrong support and was recorded as a source defect on the row.
