# KDM4B (human, O94953) notes

## 2026-12-06 - Initial PTHR10694 family review

No provider deep-research file was generated for this pass. The review was built
from the UniProt and GOA imports, the merged human KDM4C precedent in this
PTHR10694 family, PAINT provenance, GOA-cited primary papers, and cached Reactome
events.

### Family and evidence

- KDM4B is the JMJD2B/KDM4B branch of the KDM4 histone demethylase family. Its
  catalytic activity follows the KDM4A-C side of the family split.
- Hillringhaus et al. directly assayed human KDM4A-E and found that
  [source: PMID:21914792 "KDM4A/B/C accepted both H3K9 and H3K36 as substrates, whereas KDM4D/E only accepted H3K9"]. That is direct support for KDM4B H3K9me2/me3 and
  H3K36me2/me3 demethylase activity.
- A PAINT IRD loss blocks one H3K36 inference at the KDM4B subfamily node, so the
  review does not infer H3K36 from that node. The KDM4B H3K36 rows are still kept
  from the human biochemical paper itself.
- Reactome captures the ESR1-responsive KDM4B context: KDM4B is recruited to
  H3K9me3-marked estrogen-responsive enhancers through ESR1.

### Review decisions

- Generic `histone demethylase activity` and `histone H3K9 demethylase activity`
  rows were narrowed to the H3K9me2/H3K9me3 child `GO:0140684`.
- Generic `histone H3K36 demethylase activity` rows were narrowed to
  `GO:0140681`; direct KDM4B evidence from PMID:21914792 supports the refinement
  even where PAINT is deliberately lossy for this activity.
- The estrogen-responsive enhancer rows are kept as direct pathway evidence for
  KDM4B's H3K9 chromatin activity.
- The mouse brain-development ISS row was left `UNDECIDED` because this pass did
  not trace the mouse source to determine whether it shows a direct gene-product
  role or an organismal consequence.
