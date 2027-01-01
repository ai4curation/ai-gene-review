# KDM4A (human, O75164) notes

## 2026-12-06 - Initial PTHR10694 family review

No provider deep-research file was generated for this pass. The review was built
from the UniProt and GOA imports, the merged human KDM4C precedent in this
PTHR10694 family, PAINT provenance, GOA-cited primary papers, and cached Reactome
events.

### Family and evidence

- KDM4A is the JMJD2A/KDM4A branch of PANTHER PTHR10694. Its catalytic JmjN/JmjC
  core places it with the other KDM4 histone lysine demethylases.
- Hillringhaus et al. assayed the human KDM4A-E catalytic domains and found the
  key paralog split: [source: PMID:21914792 "KDM4A/B/C accepted both H3K9 and H3K36 as substrates, whereas KDM4D/E only accepted H3K9"]. That supports H3K9me2/me3 and
  H3K36me2/me3 demethylase activity for KDM4A, and it blocks propagating H3K36
  activity to KDM4D/E.
- KDM4A has a second chromatin-reader function through its tandem Tudor domain.
  The RNF8/RNF168 DNA-damage model rests on KDM4A and KDM4B masking
  pre-existing H4K20me2 from 53BP1 until ubiquitin-dependent KDM4A/B degradation
  exposes that mark.

### Review decisions

- Generic `histone H3K9 demethylase activity` rows are narrowed to
  `GO:0140684` for H3K9me2/H3K9me3 demethylation.
- Generic `histone H3K36 demethylase activity` rows are narrowed to
  `GO:0140681` for H3K36me2/H3K36me3 demethylation. The two rows that cite
  PMID:16024779 keep the biochemical claim but carry a `WRONG_REFERENCE` query:
  that abstract describes JMJD2A as an N-CoR-interacting repressor of ASCL2, not
  as an H3K36 demethylase paper.
- `GO:0140005` H4K20me2 reader activity is accepted as a core KDM4A activity.
  The DNA-damage responses that depend on exposing H4K20me2 to 53BP1 were kept as
  non-core pathway contexts rather than as a second core molecular role.
- Bare `GO:0005515` protein-binding rows were removed under the repository
  protein-binding policy.
- The HPA fibrillar-center component was left `UNDECIDED`; the mouse-derived
  pericentric heterochromatin projection was kept as non-core in deference to the
  experimental mouse source and the PMID:16732293 heterochromatin evidence.
