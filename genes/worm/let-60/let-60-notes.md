# let-60 notes

## 2026-09-30 annotation review

Provider deep research was unavailable for this review because Falcon required
`agentapi` on `PATH` and the Perplexity/OpenAI fallbacks lacked API keys. This
pass therefore used the fetched UniProt record, GOA-seeded annotation review,
cached PMID records, and the local GO-CAM/Reactome context where present.

## 2026-12-08 small-GTPase BP cleanup

The InterPro `GO:0007165` signal transduction row no longer proposes the
`GO:0007265` Ras family branch as its replacement; the InterPro signature
establishes a generic signaling role but not one specific receptor-to-Ras
route. The `GO:0007265` PAINT row is marked over-annotated as a family-level BP
bucket, and the review now keeps the named LET-23/EGFR and EGL-15/FGFR receptor
tyrosine kinase routes in `core_functions.directly_involved_in`. The three
`GO:0002119` nematode-larval-development rows are all left `UNDECIDED` pending
WormBase context: PMID:11861555 supports the retained
GO:0040026-positive-regulation rows, and PMID:21868609 visibly reports no
LET-60 gland-projection defect.
