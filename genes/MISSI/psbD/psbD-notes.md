## Curation notes

- QuickGO export is header-only; therefore no UniProt DR/InterPro/HAMAP-derived terms are listed as `existing_annotations` or proposed as `NEW`.
- Core function follows the UniProt PSII D2 reaction-center function statement, with PSII-specific electron transport rather than broad photosynthesis.

## Second look, 2026-12-22

- **GOA has no rows because UniProt deleted the entry.** The UniProt REST API returns A0A0S2RM91 as inactive, reason "Not part of a reference proteome". Its last release was 2026_01. `psbD-uniprot.txt` is that last record; do not refetch it. The empty GOA file is correct, not an unfinished stub.
- **No NEW rows are proposed**, because GOA cannot hold a row for a deleted accession. `just validate` therefore warns that the core-function terms are not among the annotations; that is expected.
- **An identical protein is still in UniProt.** `projects/PROTEOME_REMOVAL/scripts/resolve_deleted_accessions.py` finds the reviewed sorghum entry A1E9Q9 with the same sequence. It is another species, so this review was not re-keyed. Other Miscanthus sinensis reviews may have the same problem.
- **D2 gets its own role**: it holds QA and supplies no ligand to the manganese cluster [source: PMID:40657803 "QA is a one-electron carrier that is bound to the D2 protein."].
- **No GO-CAM applies.** A search of `gocams/` for the Arabidopsis accessions and locus codes (P83755, P56761, AtCg00020, AtCg00270) and for the photosystem II terms found no model.
