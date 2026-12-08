# let-60 notes

## 2026-09-30 annotation review

Provider deep research was unavailable for this review because Falcon required
`agentapi` on `PATH` and the Perplexity/OpenAI fallbacks lacked API keys. This
pass therefore used the fetched UniProt record, GOA-seeded annotation review,
cached PMID records, and the local GO-CAM/Reactome context where present.

## 2026-12-08 small-GTPase BP cleanup

The InterPro `GO:0007165` signal transduction row no longer proposes the old
`GO:0007265` Ras branch as its replacement; the InterPro signature establishes
a generic signaling role but not one specific output. The `GO:0007265` PAINT
row now uses `MODIFY` with the existing `GO:0007173` epidermal growth factor
receptor signaling pathway row, and `core_functions.directly_involved_in` drops
the family-level Ras term while retaining EGFR signaling.
