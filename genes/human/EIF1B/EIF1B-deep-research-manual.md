# EIF1B manual deep research

## Scope

Manual review covered the EIF1B UniProt record, the full fetched GOA row set,
the PTHR10388 PAINT/phylogeny receipts, the canonical EIF1 literature supporting
the family transfer, and the cached human EIF1B interaction and mRNA-bound-proteome
papers.

## Findings

- Human EIF1B is a 113-amino-acid SUI1-domain paralog of canonical EIF1. UniProt
  summarizes it as probably involved in translation and a member of the SUI1
  family.
- The PTHR10388 PAINT tree places EIF1B below the PTN000044132 eIF1 node that is
  seeded by yeast SUI1 and human EIF1 for translation-initiation-factor activity,
  43S preinitiation-complex membership and ribosomal-small-subunit binding.
- Human EIF1 and EIF1B are close vertebrate paralogs: the PANTHER 19.0 receipt
  places them under a craniate/tunicate duplication and aligns them at about
  92% identity over 106 columns.
- PMID:22681889 reports a human mRNA-bound-proteome screen that is the source
  of the EIF1B GOA HDA row, but the abstract-only cache does not name EIF1B/O60739,
  so the row is kept only as broad RNA-binding context on independent PAINT/EIF1-family
  support rather than as a locally verified protein-specific capture.
- PMID:32296183 and PMID:32814053 produced high-throughput yeast-two-hybrid
  interactions for EIF1B. None of those partners establish a specific molecular
  activity beyond the inferred SUI1/eIF1 role.

## Evidence gaps

- The fetched GOA rows, UniProt record and cached papers do not contain a focused
  low-throughput human assay placing EIF1B in a translation initiation complex.
  The accepted EIF1B functional annotations therefore rest on PAINT/InterPro
  conservation rather than a gene-specific human biochemical assay.
