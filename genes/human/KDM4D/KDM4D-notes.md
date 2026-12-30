# KDM4D (human, O75151) notes

## 2026-12-06 - Initial PTHR10694 family review

No provider deep-research file was generated for this pass. The review was built
from the UniProt and GOA imports, the merged human KDM4C precedent in this
PTHR10694 family, PAINT provenance, GOA-cited primary papers, and cached Reactome
events.

### Family and evidence

- KDM4D is a short KDM4/JMJD2 paralog that retains the JmjN/JmjC catalytic core
  but lacks the PHD and double-Tudor reader modules found in KDM4A-C.
- Hillringhaus et al. assayed human KDM4A-E side by side and separated the clade:
  [source: PMID:21914792 "KDM4A/B/C accepted both H3K9 and H3K36 as substrates, whereas KDM4D/E only accepted H3K9"]. KDM4D therefore keeps H3K9me2/me3 demethylation
  and should not inherit H3K36 activity.
- KDM4D is recruited to DNA double-strand breaks in a PARP1-dependent manner, and
  KDM4D depletion disrupts RAD51 and 53BP1 focus formation. That supports a
  non-core DNA-damage context downstream of the core H3K9 demethylase activity.

### Review decisions

- Generic `histone H3K9 demethylase activity` rows were narrowed to
  `GO:0140684`.
- H3K36 activity was not proposed, matching the KDM4D/E side of the family split.
- DNA-damage response rows were kept as non-core because the recruitment and
  repair phenotypes are context-specific outputs of KDM4D chromatin regulation.
- The two DNA-binding projections were marked over-annotated.
- The inflammatory-response IDA row was kept as non-core after PMID:35145029 linked
  KDM4D-directed Il12/Il23 expression to dendritic-cell inflammation; its PMID:21914792
  source is recorded as a wrong-reference query.
- The PMID:25124442 H3K9 row carries a `WRONG_REFERENCE` query: the abstract is a
  C. elegans JMJD-3.1 H3K27 demethylase paper rather than a direct KDM4D H3K9
  demethylase paper.
- The blood-microparticle HDA row was left `UNDECIDED`; the cached PMID:22516433
  abstract reports a large vesicle proteome and does not name KDM4D.
