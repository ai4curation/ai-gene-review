# GJA5 review notes

Automated Falcon and Perplexity-lite deep research were unavailable in this run: the wrapper reported only the claude_code provider. This review was therefore built from the seeded GOA annotations, the reviewed UniProt record, generated PANTHER/PAINT phylogenetic context, Reactome event caches where cited, and the cached primary publications. Abstract-only PMID caches were used only for claims visible in their abstracts.

## 2026-12-29 update

The rows that were unresolved have since been worked through from the cached primary papers and the rodent donor papers. Current state, 116 rows: 50 KEEP_AS_NON_CORE, 31 REMOVE, 25 ACCEPT, 6 MARK_AS_OVER_ANNOTATED, 2 UNDECIDED, 2 TOO_GENERAL.

- 2 rows remain UNDECIDED (0 of them ISS or Ensembl transfers): GO:0001525, GO:0055077.
- HuRI (PMID:32296183) protein-binding rows stay REMOVE under the repository-wide policy; GJA5 is not on the gene list of the ClinGen Mendelian project, whose exception the BMP10 review uses. The difference is policy, not evidence.
- The donor papers read for the rodent transfers now have reference entries with a reference_review.
